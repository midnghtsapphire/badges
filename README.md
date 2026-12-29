---
title: Badges
emoji: 🏅
colorFrom: yellow
colorTo: pink
sdk: static
pinned: false
license: mit
short_description: Contest entry badges and trust badges with evidence
---

# Badges

A static badge showcase by Audrey Walter-Evans, Freedom Angel Corp. It shows contest entries and the standards behind the work. Every badge says how it is backed, and links to evidence where there is some. No badge here is a certification, award, contest result or outside endorsement.

- Page: `index.html` (styles in `styles.css`)
- Live preview: https://midnghtsapphire.github.io/badges/ (once GitHub Pages is on)

## What is on the page

| Section | Count | What it shows |
|---|---:|---|
| Contest entries | 10 | Contest, entry, status (Submitted, In progress, Upcoming), date, deadline, link |
| Trust and authority: working standards | 6 | Open source licenses, WCAG AAA automated checks, neurodivergent-friendly design, ledger and changelog, no secrets found in repo scan, runs locally |
| Public records | 2 | ORCID researcher record, Colorado corporation |
| About the founder | 2 | Native Hawaiian family heritage, disabled founder (self-described) |
| Bots and agents | 0 | Placeholder until per-bot badges are published in the standards repository under `Library/badges/` |

## Files

| Path | What it is |
|---|---|
| `badges.json` | All badge data: status, criterion, scope, evidence, checked date, limits |
| `build.py` | Rebuilds every badge, stub, snippet and the page from `badges.json` (Python standard library only) |
| `badges/contest/`, `badges/trust/` | One SVG per badge |
| `badges/shields/` | Shields-style SVG per badge, for READMEs |
| `badges/openbadges/` | Open Badges 3.0 JSON stub per trust badge, unsigned and self-issued |
| `SNIPPETS.md` | Markdown snippets to paste into READMEs |
| `Library/` | Sources: council notes, council prompt, scan record |
| `DEPLOY-HUGGINGFACE.md` | How to publish this as a Hugging Face Space |
| `CHANGELOG.md`, `LEDGER.md` | Change history and work record |

## Badge rules used

1. Contest badges record entries only. They never claim a win, placement or prize.
2. Every trust badge states its criterion, scope, evidence, check date and limits.
3. Every trust badge shows its basis: Public record, Automated check, Self-attested, or Self-described.
4. Status is shown by shape and words, not by color alone.
5. White or pale backgrounds, near-black outlined symbols, WCAG AAA contrast, keyboard focus visible, alt text on every image.

## Update

Edit `badges.json`, then run `python3 build.py`. Record the change in `CHANGELOG.md` and `LEDGER.md` in the same commit.

## License

MIT. See `LICENSE`.
