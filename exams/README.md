# Taking DevCloudly practice exams locally

Take a practice exam from https://devcloudly.onigix.com inside a markdown file: tick an option with `- [x]`, then submit it to the site with `exam.py`. The result, the explanation and the references are written back into the markdown file.

The script currently serves one exam:

| | |
|---|---|
| Exam | SAP-C02 – Practice Exam 1 (JBS), 75 questions |
| URL | https://devcloudly.onigix.com/exams/100069/practice |
| Working file | `SAP-C02-practice-exam-1-JBS.md` |
| Data | `SAP-C02-practice-exam-1-JBS.json` (questions, options, your choices, explanations) |

## Setup (once per machine)

You need `python3` and `curl`. The cookie and config live in `~/.config/devcloudly/`, **outside the repo**: the repo is public, and the cookie holds your Google login session.

```sh
mkdir -p ~/.config/devcloudly && chmod 700 ~/.config/devcloudly
```

### 1. Get the cookie

1. Open Chrome, log in to https://devcloudly.onigix.com, and open the exam page.
2. Press F12, open the **Network** tab, and reload the page (F5).
3. Click the first request to `devcloudly.onigix.com` (usually `practice`).
4. Under **Request Headers**, find the `cookie:` line, right-click it and choose **Copy value**.
5. Save the value to the cookie file:

```sh
cat > ~/.config/devcloudly/cookie.txt    # paste, press Enter, then Ctrl+D
chmod 600 ~/.config/devcloudly/cookie.txt
```

A valid cookie string looks like this:

```
locale=vi; sb-scefprmirbvshsarxgrt-auth-token.0=base64-eyJ...; sb-scefprmirbvshsarxgrt-auth-token.1=...
```

Only `locale` and the `sb-scefprmirbvshsarxgrt-auth-token.N` parts matter. Other cookies (Google Analytics, for example) can stay or go.

### 2. Get the Supabase config (for automatic login renewal)

The site logs in through Supabase, and an access token lives about an hour. On every API call, `exam.py` checks the token: with less than 5 minutes left, it uses the refresh token to get a new one and rewrites `cookie.txt`. For that it needs Supabase's URL and public (publishable) key.

1. Still in the **Network** tab, type `supabase` in the filter box.
2. Click a request to `scefprmirbvshsarxgrt.supabase.co` and copy its `apikey` header. This is a public key, not a secret. If no request shows up, log out and log back in.
3. Create the config file:

```sh
cat > ~/.config/devcloudly/supabase.json <<'EOF'
{"url": "https://scefprmirbvshsarxgrt.supabase.co", "key": "<paste the apikey here>"}
EOF
chmod 600 ~/.config/devcloudly/supabase.json
```

### 3. Check it works

```sh
python3 exams/exam.py refresh   # prints when the token expires
python3 exams/exam.py init      # pulls your choices from the site and rebuilds the md
python3 exams/exam.py status    # answered, correct, next question
```

## Taking the exam

1. Open `SAP-C02-practice-exam-1-JBS.md`, read a question, and change `- [ ]` to `- [x]` on the option you pick. A question with a `*(Select TWO.)*` line (or THREE…) needs that many ticks.
2. See which ticked questions are not submitted yet:

   ```sh
   python3 exams/exam.py pending      # prints e.g.: 29 B
   ```

3. Submit one question:

   ```sh
   python3 exams/exam.py submit 29 B    # multi-answer: submit 30 AC
   ```

   This sends your choice to the site as it is, right or wrong, reads the result back, and updates the json and md:
   - the question header becomes `## 29 ✅` (right) or `## 29 ❌` (wrong), and the `[x/75]` count on the first line goes up
   - `✅` at the start of **every** correct option
   - `❌` at the start of each option you picked wrongly
   - **Explanation** and **References** below the options

4. When all 75 are answered, submit the exam:

   ```sh
   python3 exams/exam.py complete
   ```

With Claude Code: after ticking, send `@exams/SAP-C02-practice-exam-1-JBS.md#L<line> submit` and Claude runs `pending` and `submit` for you. To study a question in depth, type `/socratic-tutor` (see `AGENTS.md`).

## Commands

| Command | What it does |
|---|---|
| `init` | Pulls your current choices from the site and rebuilds the md. Use it after answering on the web, or when the md got broken. |
| `pending` | Lists questions whose ticks in the md differ from the saved choice |
| `submit N LETTERS` | Submits the answer to question N |
| `status` | Answered, correct, next unanswered question |
| `fetch-expl` | Reloads the official explanations for all 75 questions from the site's CDN |
| `refresh` | Renews the token now (rarely needed: every command renews it) |
| `complete` | Submits the whole exam |
| `explain N` | Stores your own explanation for question N (read from stdin). Shown only when there is no official explanation. |

## How it works

```
md file (tick [x]) ──pending──▶ exam.py ──submit──▶ dccfapi.onigix.com
                                   │                     │
                                   ◀────── result ───────┘
                                   │
                 write json + rebuild md (✅/❌, explanation)
```

- API: `https://dccfapi.onigix.com/api/exams/<examId>/results/<resultId>`
  - `GET`: state of the attempt
  - `POST /submit-answer`: submit one question, body `{questionId, selectedAnswer}`
  - `POST /complete`: submit the exam
- Because the API is on another domain, the site sends the cookie string in both the `Authorization` and `Cookie` headers. `exam.py` does the same.
- Explanations are not in the API. They are at `https://dccnd.mienphiday.io.vn/explanations/exam_<examId>.json?v=<version>`, with `version` from `/version.json`.
- `resultId` (`RID` in `exam.py`) identifies the current **attempt**. If you restart the exam on the web, the site creates a new attempt and `RID` must change: find it in the Network tab, in a request to `dccfapi.onigix.com/.../results/<resultId>`.

## Troubleshooting

| Symptom | Fix |
|---|---|
| `REFRESH FAILED` | The refresh token expired or was revoked. Log in again on the web and redo "Get the cookie". |
| `KeyError` or a JSON error on an API call | The cookie is malformed: check the `sb-...-auth-token.0`, `.1` parts. |
| The web logs you out after the script runs | Expected. The script used the refresh token for a new session, which ends the browser's. Log in again on the web. |
| Ticks in the md disappeared | `init` rebuilds the md from submitted data. Ticked-but-unsubmitted questions must be ticked again, so run `pending` before `init`. |

## Another exam

Exams are listed in `EXAMS` at the top of `exam.py`: exam id, result id (the `resultId` in the practice URL, e.g. `.../exams/100070/practice?resultId=c684...`), file name, md title, and whether it is in exam mode. To add one, start it on the web, add a line to `EXAMS`, then run `python3 -I exams/exam.py -e <key> build` (creates the json and md) and `fetch-expl` (explanations).

Commands act on the newest exam by default; add `-e <key>` for another, e.g. `python3 -I exams/exam.py -e 1 status`.

**Exam mode** (the site's "chế độ thi"): ✅/❌, the right answer and explanations stay hidden in the md and in `submit`/`status` output until `complete`, which then reveals them.
