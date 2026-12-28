# RRB NTPC · SSC Practice Lab

A static, browser-based 200-question practice website built from the first 200 numbered entries in the uploaded `NTPC CHEAT SHEET 1-200` PDF (pages 1–7).

## What is included

- Exactly 200 MCQs, each mapped to one source entry (Q1–Q200).
- SSC/RRB NTPC-style question framing, including standard MCQs and statement-combination questions.
- One question at a time, submit/feedback, skip and doubtful/guessed marking.
- Mistake Bank for wrong, skipped and doubtful questions.
- Retest mode. A mistake is only marked mastered after two correct retest attempts without marking it doubtful.
- Checkpoint summaries every 20 completed questions.
- Accuracy, score, topic performance and source coverage report.
- Browser-local progress saving plus JSON export/import for backups or moving to another device.
- English-only interface.

## Imported starting point

The site starts at Question 39. It carries forward the chat session's recorded results for Questions 1–38: 34 correct and 4 incorrect. The Mistake Bank contains Q13, Q21, Q22 and Q25.

## Run locally

Because the quiz loads `questions.json`, serve this folder over HTTP instead of opening `index.html` directly.

With Python installed, open a terminal in this folder and run:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000`.

## Publish free with GitHub Pages

1. Create a new public repository on GitHub, for example `rrb-ntpc-practice`.
2. Upload `index.html`, `questions.json` and `README.md` to the repository root and commit the files.
3. Open **Settings → Pages** in that repository.
4. Under **Build and deployment**, choose **Deploy from a branch**.
5. Select branch **main** and folder **/(root)**, then save.
6. GitHub Pages will show the published site URL in the Pages settings once deployment finishes.

GitHub Pages serves the static site. It does not provide a database or server-side session store for this app. Progress is saved in the browser's local storage, so it remains on the same browser/device. Use **Export progress** and **Import backup** to transfer progress between devices.

## Important source note

The question wording and explanations are based on the PDF's first 200 numbered entries. The app labels questions as SSC/RRB NTPC-style practice, but does not claim that these are verified previous-year questions. Dated or source-specific details are reproduced for practice rather than independently refreshed. If the source itself contains a factual error or outdated statement, the practice explanation may inherit it; verify time-sensitive facts separately before the exam.
