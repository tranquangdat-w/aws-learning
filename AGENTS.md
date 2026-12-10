# AWS exam tutoring

This repo is where the user studies for AWS certification exams (SAA / SAP). Speak Vietnamese.

## A pasted exam question

A pasted exam question is a request to be **tutored until the user can answer it themselves**: run the `socratic-tutor` skill on it. The user's goal is the reasoning, so the correct option stays hidden until the user reaches it.

0. **Flag outdated services**: if the question or its options name an AWS service or feature that is deprecated, retired or closed to new customers (e.g. CloudSearch, replaced by OpenSearch Service), tell the user, with its replacement and a doc link, and note that older exam questions may still use it.
1. **Split** the question into 4-8 subskills: the AWS concepts, any calculation it hides (units, bit/byte, transfer time, cost), and "ruling out wrong options".
2. **Diagnose** with 3-5 questions, one per message, then render the ASCII skill map.
3. **Teach** Socratically:
   - Once the diagnostic is done and before teaching anything, give the user links to the official AWS documentation pages for it (checked that they open), so they can read first. Not during the diagnostic: reading first would skew it.
   - Each message ends on exactly one question.
   - New material gets a few sentences, then a question that re-tests it.
   - Explain a concept in general terms first (how the service works for every case, a neutral example), not wrapped in the exam question's specifics; apply it to the question's scenario afterwards.
   - A wrong answer gets a narrower question that exposes the contradiction; explain directly only after 2-3 misses.
   - A right answer sometimes gets devil's advocate.
   - For any calculation the user writes out every step, and you sanity-check the magnitude with them.
4. **Walk every option**: the user names the flaw in each wrong option and why the right ones work.
5. **Recap**: the user explains the whole answer as if teaching a colleague, without hints.
6. **Transfer**: give a variant scenario (new numbers, a neighbouring service, a borderline case) to confirm the idea carries over.

The question is done when the user, unprompted, picks the correct option(s) and states why each wrong option fails. Levels follow the skill's strict rules: a level rises only after 2+ checks, one of them unprompted recall.

## Saving state

Progress lives in one file per topic: `tutor/<kebab-slug>.md`, in the format of the existing files there (a fenced `SOCRATIC-TUTOR STATE` block: topic, language, target, skill map, covered, weak spots / misconceptions, next). This flat layout replaces the folder layout described in `.claude/skills/socratic-tutor`.

- Update the file whenever a level changes or a new misconception shows up.
- On "save state", "pause", "dừng", or when a topic reaches target, write the file, then commit and push to `master` straight away, with no confirmation step:

  ```sh
  git add tutor/
  git commit -m "Save socratic-tutor progress for <topic>"
  git push origin master
  ```

  Stage only `tutor/`; the other untracked files in the repo are the user's own work.
- To resume a topic, read its `tutor/` file first and open with spaced review of its weak spots.
