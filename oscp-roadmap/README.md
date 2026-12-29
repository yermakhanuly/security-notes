# Security engineer roadmap

The website is `index.html`. `ROADMAP.md` has the same plan as plain text. Both are built from the files in `source/`, so do not edit them by hand.

## Edit and publish

1. Change a file in `source/`.
2. Run `python3 source/build.py --web` in this folder.
3. Commit and push to `main`. GitHub Pages publishes this folder automatically.

## Files in `source/`

- `part1.txt`, `part2.txt`: the 390 days
- `quiz.txt`: weekly quizzes
- `build.py`: OSCP topics, order and links
- `sessions.txt`: OSCP practice tasks
- `terms.txt`: OSCP terms in plain words
- `template.html`, `web.html`: the page, and saving progress in the browser

Never renumber days or change the ids in `sessions.txt`. Saved progress depends on them.

## Progress

Ticks, notes and breaks are saved only in the browser you use. They do not sync between devices, and clearing browser data deletes them.
