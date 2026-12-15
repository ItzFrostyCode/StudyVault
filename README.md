# StudyVault

Review and quiz from school handouts only. No timer. Progress is saved in the browser.

## Open

Double-click `index.html`, or:

    python3 -m http.server 8080

then open http://localhost:8080.

## Add or update handouts

    python3 -m pip install pypdfium2 pdfplumber
    python3 tools/build.py

By default it reads `~/Documents/Handouts/Information Technology/4th Year/1st Semester`; pass another folder to read that instead:
`python3 tools/build.py "<folder>"`. If the folder is missing or has no handouts, nothing is changed.
Euthenics is left out. Activity, lab, task performance, quiz, assignment, seatwork, checklist and worksheet files are skipped,
and so are whole books.

## How questions are made

Every question is cut from the handout's own sentences, with its page number:

- Term questions (multiple choice or typed): "Term - definition" or "Term is ..." statements.
  Wrong choices are other terms from the same handout, then from the same subject when the handout has too few.
- Enumeration: a heading or lead-in followed by a list (multiple choice asks for the correct list).

Tables drawn with lines in the PDF are rebuilt as real tables in **Read handout** (questions still come from the plain text).
Tables that are pictures in the PDF are typed in by hand in `PICTURE_TABLES` in `tools/reviewed.py`.

`tools/reviewed.py` holds the corrections and the hand-traced enumerations for the current handouts;
the build stops if anything in it is not in the PDF. A newly added handout has automatic questions only.

Text is extracted automatically, so check **Open PDF** if a question reads oddly.

## Key questions first

Every handout used to give hundreds of questions, many of them the same fact asked two or three ways. `tools/curate.py`
(run by the build) now:

- drops a fact asked twice, inside a handout and between the handouts of a subject, prelim to final, and prompts that
  only make sense after the sentence before them;
- marks each remaining question **key** (the concepts the handout names, short lists, one per fact, spread over every
  section) or **detail** (the finer facts: why, how, numbers, figure readings).

The Reviewer and the Exam use the key questions. **Include detail questions** (Reviewer menu, or the exam setup) adds the
rest, so nothing from the handout is lost. The exam uses every question by default (10, 20, 35 and 50 are shortcuts) and takes questions from every
handout you picked, so no term is left out.

## Listen

**Listen** in the Reviewer and in **Read handout** reads aloud with the device's own voice (free, works offline with a
built-in voice). It starts at what is on screen, highlights the item it is reading and marks the word being said (word by word), and tapping a question or paragraph
reads from there. Brackets, acronym-only asides, citations, bullets and symbols are not read out; blanks are read as
"blank", and an acronym's full form is said the first time it comes up. When answers are hidden, it waits a few
seconds before saying the answer. Speed and voice are in the player; "Natural", "Premium" or "Enhanced" voices sound
the most human (Edge has Natural voices; on a Mac or iPhone, download one under Settings → Accessibility → Spoken Content).

## Install as an app

Open StudyVault from a web address (GitHub Pages, or `python3 -m http.server` locally), then go to
**Settings → Install the app**. On iPhone/iPad use Safari's Share → *Add to Home Screen*.
The installed app opens in its own window and works offline. After changing app files, bump `VERSION` in `sw.js`.

## Handouts are not in this repository

The handout PDFs are school material, so `handouts/` is in `.gitignore` and is never pushed.
On the published site, **Open PDF** only works on a computer that has the `handouts/` folder locally.
