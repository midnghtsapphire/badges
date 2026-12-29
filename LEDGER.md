# LEDGER — badges

## 2026-12-29 09:40 MT — Badge showcase created

- **Requested by:** Audrey Walter-Evans, 2026-12-29 9:14 AM MT: "Generate a new hugging face for badges - put all contests public and internal badges that help authority. Trust et al; ask the whole team, kimi, claude, chatgpt the council google-chatgpt et al and more for it expert atomic level stuff."
- **Files:** `index.html`, `styles.css`, `badges.json`, `build.py`, `badges/**`, `SNIPPETS.md`, `README.md`, `DEPLOY-HUGGINGFACE.md`, `LICENSE`, `Library/**`, `CHANGELOG.md`, `LEDGER.md` (all added).
- **Contest badges (10):** OpenClaw Round 2 (Submitted, DEV post published 2026-12-20, checked live); Vesuvius December 2026 Monthly Progress Prize (In progress: repo public, submission draft says not yet submitted, no confirmation found); Vesuvius 3D Ink Detection (In progress, due 2027-01-11 12:59 AM MT); Open Agentic Web / Notes Desk (In progress); AWS Amplify / One Thing Now (In progress); ContextCon / MindMappr Remembers (In progress); VisionPsy / See For Me (Upcoming: submissions open 2027-01-11); Twilio Voice AI / ClearLine (In progress); Nebius AI Builder / Hearth (In progress); W4A 2027 / Linear A Universal Tester (In progress).
- **Trust badges (10):** Open Source Licenses (public record), WCAG AAA Automated Checks (automated, Linear A Universal Tester only), Neurodivergent-Friendly Design (self-attested), Ledger and Changelog in Every Repo (public record), No Secrets Found in Repo Scan (gitleaks 8.21.2, 0 findings), Runs Locally (public record), ORCID Researcher Record (public record), Colorado Corporation (self-attested), Native Hawaiian Family Heritage (self-described), Disabled Founder (self-described).
- **Decisions:**
  - The Vesuvius Monthly entry is shown as In progress, not Submitted, because the only record found (`vesuvius-monthly-submission.md`, 2026-12-28) says "Nothing has been submitted."
  - "Human-Reviewed" was left out: no record of a human review was found.
  - "Security Scanned" names gitleaks, the tool actually run. GitGuardian and Trivy were not used.
  - Personal statements are in a separate "About the founder" section, as the council advised.
- **Council:** Kimi (moonshotai/kimi-k3.2-flash), Claude (anthropic/claude-haiku-5.5), GPT (openai/gpt-6-luna), Gemini (google/gemini-3.1-flash-lite), DeepSeek (deepseek/deepseek-v4.1-flash-1214), Grok (x-ai/grok-4.20). Seven calls, total $0.0121. Details in `Library/council-notes.md`.
- **Sources:** contest drafts in the contest pack folder; public contest repositories; DEV API for the OpenClaw post; ORCID public API; Zenodo API. Listed in `Library/README.md`.
- **Open / handoff:** Hugging Face Space publish waits on a Hugging Face sign-in for @LivingAloha. Public visibility of this repository and GitHub Pages wait on Audrey's yes. Bot and agent badges: `Library/badges/` in the standards repository did not exist yet on 2026-12-29; link them when published.

## 2026-12-29 09:50 MT — Vesuvius statuses corrected; repository made public

- **Requested by:** Audrey Walter-Evans, 2026-12-29 9:14 AM MT ("put all contests public").
- **Change:** `badges.json` statuses for `vesuvius-monthly-progress` (Submitted 2026-12-28; email receipt for the December 2026 Progress Prizes form at 4:52 PM MT) and `vesuvius-3d-ink` (Submitted 2026-12-29; Google Form showed "Your response has been recorded."). Rebuilt with `build.py`; regenerated `index.html`, `SNIPPETS.md` and four Vesuvius SVGs.
- **Supersedes:** the earlier decision above to show the Vesuvius Monthly entry as In progress, which was based on a draft file written before submission.
- **Visibility:** repository set to public and GitHub Pages enabled from `main` so the showcase has a live preview. Hugging Face Space still waits on a sign-in for @LivingAloha.
- **Files:** `badges.json`, `index.html`, `SNIPPETS.md`, `badges/contest/vesuvius-*.svg`, `badges/shields/contest-vesuvius-*.svg`, `CHANGELOG.md`, `LEDGER.md` (modified). Nothing deleted.
