# Security Engineer Roadmap — OSCP+ Edition

This folder contains the interactive 390-day security-engineering curriculum and a 37-session OSCP+ practical completion track, including three mock assessments.

## Local preview

1. Run `python3 build_site.py` from this directory.
2. Open `index.html` in a browser. Markdown rendering and sanitization libraries load from jsDelivr, so an internet connection is needed.
3. Task progress is saved in the current browser's local storage and does not sync across devices.

## Publishing

The repository-level workflow at `.github/workflows/deploy-pages.yml` deploys this folder to GitHub Pages on pushes to `main`, once Pages is enabled and supported for the repository's plan.

Expected URL: https://yermakhanuly.github.io/security-notes/

The repository is currently private. Published GitHub Pages content is publicly accessible. GitHub Pages for private repositories requires a qualifying paid GitHub plan. Do not make the repository public unless you intend to expose all its contents.

## Updating

Edit `ROADMAP.md`, run `python3 build_site.py` to regenerate `index.html`, then commit the changes to `main`.

## Notes

- This is a static site with no server-side accounts or database.
- Clearing browser site data removes saved progress.
- Practise only in authorised labs or systems for which you have permission.
- Recheck OffSec's current Body of Knowledge, Candidate Handbook, and provider lab access terms before relying on any exam detail or resource.
