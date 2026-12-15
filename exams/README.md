# Làm đề thi thử DevCloudly ở local

Làm đề thi thử trên https://devcloudly.onigix.com ngay trong file markdown: tick đáp án bằng `- [x]`, rồi nộp lên site bằng `exam.py`. Kết quả, lời giải thích và tài liệu tham khảo được ghi lại vào file markdown.

Hiện script mới chỉ phục vụ một đề:

| | |
|---|---|
| Đề | SAP-C02 – Đề thi thử 1 (JBS), 75 câu |
| URL | https://devcloudly.onigix.com/exams/100069/practice |
| File làm bài | `SAP-C02-de-thi-thu-1-JBS.md` |
| Dữ liệu | `SAP-C02-de-thi-thu-1-JBS.json` (câu hỏi, đáp án, lựa chọn của bạn, giải thích) |

## Cài đặt (làm một lần trên mỗi máy)

Cần có `python3` và `curl`. Cookie và cấu hình nằm trong `~/.config/devcloudly/`, **không nằm trong repo**: repo là public, mà cookie lại chứa phiên đăng nhập Google của bạn.

```sh
mkdir -p ~/.config/devcloudly && chmod 700 ~/.config/devcloudly
```

### 1. Lấy cookie

1. Mở Chrome, đăng nhập vào https://devcloudly.onigix.com, rồi mở trang làm đề.
2. Bấm F12, vào tab **Network**, rồi tải lại trang (F5).
3. Bấm vào request đầu tiên tới `devcloudly.onigix.com` (thường là `practice`).
4. Trong **Request Headers**, tìm dòng `cookie:`, chuột phải và chọn **Copy value**.
5. Ghi giá trị đó vào file cookie:

```sh
cat > ~/.config/devcloudly/cookie.txt    # dán vào, Enter, rồi Ctrl+D
chmod 600 ~/.config/devcloudly/cookie.txt
```

Chuỗi cookie hợp lệ có dạng:

```
locale=vi; sb-scefprmirbvshsarxgrt-auth-token.0=base64-eyJ...; sb-scefprmirbvshsarxgrt-auth-token.1=...
```

Chỉ cần giữ `locale` và các phần `sb-scefprmirbvshsarxgrt-auth-token.N`. Các cookie khác (ví dụ của Google Analytics) có hay không đều được.

### 2. Lấy cấu hình Supabase (để tự gia hạn đăng nhập)

Site đăng nhập bằng Supabase, và access token chỉ sống khoảng 1 giờ. Mỗi lần gọi API, `exam.py` kiểm tra token: nếu còn dưới 5 phút thì dùng refresh token để xin token mới, rồi ghi đè lại `cookie.txt`. Để làm được việc này, script cần URL và public key (publishable key) của Supabase.

1. Vẫn ở tab **Network**, gõ `supabase` vào ô lọc.
2. Bấm vào một request tới `scefprmirbvshsarxgrt.supabase.co`, rồi copy giá trị header `apikey`. Đây là public key, bản thân nó không phải bí mật. Nếu không thấy request nào thì đăng xuất rồi đăng nhập lại.
3. Tạo file cấu hình:

```sh
cat > ~/.config/devcloudly/supabase.json <<'EOF'
{"url": "https://scefprmirbvshsarxgrt.supabase.co", "key": "<dán apikey vào đây>"}
EOF
chmod 600 ~/.config/devcloudly/supabase.json
```

### 3. Kiểm tra

```sh
python3 exams/exam.py refresh   # in ra giờ hết hạn của token
python3 exams/exam.py init      # đồng bộ lựa chọn từ site về và dựng lại file md
python3 exams/exam.py status    # số câu đã làm, số câu đúng, câu tiếp theo
```

## Cách làm bài

1. Mở `SAP-C02-de-thi-thu-1-JBS.md`, đọc câu hỏi, rồi đổi `- [ ]` thành `- [x]` ở đáp án bạn chọn. Câu có dòng `*(Select TWO.)*` (hoặc THREE…) thì tick đủ số ô đó.
2. Xem những câu đã tick mà chưa nộp:

   ```sh
   python3 exams/exam.py pending      # ví dụ in ra: 29 B
   ```

3. Nộp từng câu:

   ```sh
   python3 exams/exam.py submit 29 B    # câu chọn nhiều đáp án: submit 30 AC
   ```

   Lệnh này gửi lựa chọn của bạn lên site (đúng hay sai đều gửi nguyên lựa chọn), đọc lại kết quả, rồi cập nhật file json và md:
   - tiêu đề câu thành `## 29 ✅` (đúng) hoặc `## 29 ❌` (sai), và số `[x/75]` ở dòng đầu tăng lên
   - `✅` đứng đầu **mọi** đáp án đúng
   - `❌` đứng đầu đáp án bạn chọn sai
   - bên dưới là **Giải thích** và **Tài liệu**

4. Làm xong cả 75 câu thì nộp bài:

   ```sh
   python3 exams/exam.py complete
   ```

Làm cùng Claude Code: tick xong thì nhắn `@exams/SAP-C02-de-thi-thu-1-JBS.md#L<dòng> submit`, Claude sẽ chạy `pending` và `submit` giúp bạn. Muốn học kỹ một câu thì gõ `/socratic-tutor` (xem `AGENTS.md`).

## Các lệnh

| Lệnh | Việc làm |
|---|---|
| `init` | Lấy lựa chọn hiện tại trên site về và dựng lại file md. Dùng khi bạn đã làm thêm trên web, hoặc khi file md bị sửa hỏng. |
| `pending` | Liệt kê các câu mà ô tick trong md khác với lựa chọn đã lưu |
| `submit N LETTERS` | Nộp đáp án cho câu N |
| `status` | Số câu đã làm, số câu đúng, câu chưa làm tiếp theo |
| `fetch-expl` | Tải lại lời giải thích chính thức từ CDN của site cho cả 75 câu |
| `refresh` | Gia hạn token ngay (thường không cần, vì mọi lệnh đều tự gia hạn) |
| `complete` | Nộp cả bài thi |
| `explain N` | Ghi lời giải thích riêng cho câu N (đọc từ stdin). Chỉ hiện khi câu đó không có lời giải thích chính thức. |

## Cách hoạt động

```
file md (tick [x]) ──pending──▶ exam.py ──submit──▶ dccfapi.onigix.com
                                   │                     │
                                   ◀──── kết quả ────────┘
                                   │
                  ghi json + dựng lại md (✅/❌, giải thích)
```

- API: `https://dccfapi.onigix.com/api/exams/<examId>/results/<resultId>`
  - `GET`: trạng thái bài làm
  - `POST /submit-answer`: nộp một câu, body `{questionId, selectedAnswer}`
  - `POST /complete`: nộp bài
- Vì gọi khác domain, site gửi chuỗi cookie trong cả header `Authorization` lẫn `Cookie`. `exam.py` làm giống hệt như vậy.
- Lời giải thích không có trong API. Nó nằm ở `https://dccnd.mienphiday.io.vn/explanations/exam_<examId>.json?v=<version>`, với `version` lấy từ `/version.json`.
- `resultId` (`RID` trong `exam.py`) là mã của **lượt làm bài** hiện tại. Nếu bạn bấm làm lại đề trên web, site tạo một lượt mới, và phải sửa `RID`: lấy nó trong tab Network, ở request tới `dccfapi.onigix.com/.../results/<resultId>`.

## Xử lý lỗi

| Triệu chứng | Cách sửa |
|---|---|
| `REFRESH FAILED` | Refresh token đã hết hạn hoặc bị thu hồi. Đăng nhập lại trên web, rồi làm lại bước "Lấy cookie". |
| `KeyError` hoặc lỗi JSON khi gọi API | Cookie sai định dạng: kiểm tra lại các phần `sb-...-auth-token.0`, `.1`. |
| Web bị đăng xuất sau khi chạy script | Bình thường. Script đã dùng refresh token để xin phiên mới, nên phiên trên trình duyệt hết hiệu lực. Chỉ cần đăng nhập lại trên web. |
| Ô tick trong md bị mất | `init` dựng lại md từ dữ liệu đã nộp. Câu nào tick mà chưa nộp thì phải tick lại, nên hãy chạy `pending` trước khi chạy `init`. |

## Làm một đề khác

`exam.py` hiện cố định `EXAM`, `RID` và `NAME` cho đề 100069. File json ban đầu được tạo một lần bằng cách đọc dữ liệu trong trang `practice` (Next.js payload). Bước này chưa có lệnh riêng. Muốn làm đề khác thì nhờ Claude tạo file json cho đề mới, rồi sửa ba hằng số đó.
