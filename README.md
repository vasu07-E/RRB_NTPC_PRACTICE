# ExamForge — SSC & RRB NTPC Practice Lab

A browser-based General Awareness practice dashboard containing **2,000 MCQs generated from the facts in `CHEAT SHEET ENG COMPILATION.pdf`**. Each question includes its topic, difficulty tag, answer explanation and source PDF page.

## Start on Windows

1. Extract the ZIP package into a folder.
2. Make sure Python 3 is installed.
3. Double-click `RUN-LOCAL.bat`.
4. The practice lab opens at `http://127.0.0.1:8000`.
5. Keep the black server window open while practising. Close it or press Ctrl+C to stop the server.

If double-clicking the batch file does not work, open a terminal in this folder and run:

```bash
python -m http.server 8000 --bind 127.0.0.1
```

Then open `http://127.0.0.1:8000` in your browser.

## Publish as a public website with GitHub Pages

The package is a static website; it does not need a paid web server.

1. Open the repository `https://github.com/vasu07-E/RRB_NTPC_PRACTICE`.
2. Choose **Add file → Upload files**.
3. Extract this ZIP first, then upload the *contents* of the extracted folder into the repository root. Do not upload only the ZIP file.
4. Commit the files to the `main` branch.
5. Open **Settings → Pages**.
6. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/(root)`, then save.
7. Wait for the Pages deployment workflow in the **Actions** tab to finish successfully.

The expected Pages address is:

`https://vasu07-e.github.io/RRB_NTPC_PRACTICE/`

That address is not live until GitHub Pages finishes deployment. The uploaded repository should contain `index.html`, `app.js`, `styles.css`, `questions.json`, `summary.json`, `source.pdf`, `manifest.webmanifest`, and `sw.js` at its root.

## What is included

- 2,000 four-option, source-page-linked MCQs.
- Topic and difficulty filters.
- Learning practice (answer and explanation after each question).
- Mock test mode (answers hidden until submission).
- RRB-style score: +1 / −1⁄3 / 0.
- SSC CGL/CHSL-style score: +2 / −0.5 / 0.
- Mistake bank, retests, bookmarks, question search and test history.
- Browser-local progress storage, plus JSON export/import backups.
- Original PDF for checking the source page.

## Important scope and limitations

- These questions are **newly constructed practice MCQs based on source facts**. They are not authenticated or verbatim SSC/RRB previous-year questions.
- The source document is a General Awareness / General Studies cheat sheet. This is not a complete Quantitative Aptitude, Reasoning and English mock-test platform.
- The question facts have been extracted, cleaned and linked to source pages. The entire 2,000-fact document has not been independently re-verified against official reference books or government publications. Check especially time-sensitive, legal and statistical claims against current official sources before treating them as authoritative.
- Progress is stored in the browser's local storage on that device. There is no user account or cloud synchronisation. Use **Export progress** and **Import progress** to move data to another browser/device.
- For offline use after first load, open the site once over HTTPS (GitHub Pages) or local HTTP. The service worker then caches the practice files.

## Project files

- `questions.json` — complete question bank.
- `summary.json` — topic counts and coverage metadata.
- `source-fact-register.csv` — searchable source fact register.
- `source.pdf` — original source PDF.
- `index.html`, `styles.css`, `app.js` — practice dashboard.
