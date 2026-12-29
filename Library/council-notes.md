# Council notes: badge design advice

Date: 2026-12-29 (Mountain Time). Six AI models were asked the same question through OpenRouter, for expert advice on a public badge showcase. Their answers are copied below, followed by what was adopted.

## Spend

| Call | Model | Cost (USD) |
|---|---|---:|
| Kimi, first try (all output went to reasoning, no answer) | `moonshotai/kimi-k3.2-flash` | 0.001805 |
| Kimi, retry with low reasoning effort | `moonshotai/kimi-k3.2-flash` | 0.001399 |
| Claude | `anthropic/claude-haiku-5.5` | 0.001432 |
| GPT | `openai/gpt-6-luna` | 0.000502 |
| Gemini | `google/gemini-3.1-flash-lite` | 0.001664 |
| DeepSeek | `deepseek/deepseek-v4.1-flash-1214` | 0.000237 |
| Grok | `x-ai/grok-4.20` | 0.005054 |
| **Total** | 7 calls | **0.0121** |

Budget was under $2. Model IDs were checked against OpenRouter's /models list first. Cheap tiers were chosen.

## The question asked

See `Library/council-prompt.md`.

# Synthesis: what was adopted

Where the models agreed, and what the page does:

1. **Three separate groups.** Contest entries, standards/records, and bots/agents are separate sections. Personal statements (family heritage, disability) sit in their own "About the founder" section, apart from quality claims, as Kimi, Claude, GPT and DeepSeek advised.
2. **Every badge carries the same fields:** name, status or basis, criterion, scope, evidence links, checked date, and limits. This matches the required-field lists from all six.
3. **Closed status words for contests:** Submitted, In progress, Upcoming. No win, placement or prize is claimed anywhere.
4. **Visible basis label on every trust badge:** Public record, Automated check, Self-attested, or Self-described. The word "verified" is not used alone, and "certified" is not used at all.
5. **Exact, narrow claims.** The accessibility badge says "WCAG AAA Automated Checks" and "0 violations (automated)", names the tools and scope, and states that user testing is not done. The secrets badge says "No Secrets Found in Repo Scan", names gitleaks and the date, and states the limits.
6. **Status is never shown by color alone.** Each contest status has a shape (filled circle, half circle, empty circle), a word, and an icon. Self-attested and self-described badges use a dashed border.
7. **Accessible design.** White cards on a pale background (#fffdf7), near-black text and outlines (#1a1a1a), 3 px card borders, visible 4 px focus ring, skip link, alt text on every badge image, text status in the page itself, 44 px link targets, reduced-motion respected.
8. **One data file.** `badges.json` is the source; `build.py` regenerates the SVGs, shields-style SVGs, snippets, Open Badges stubs and `index.html`.
9. **Open Badges 3.0 stubs.** Each trust badge has a JSON-LD stub with the OB 3.0 and VC 2.0 contexts, `OpenBadgeCredential` type, issuer, `validFrom`, achievement with criteria, and evidence. There is no `proof`, and each stub says it is unsigned and self-issued, so it is not a verifiable credential.
10. **shields.io conventions.** Flat style, label on the left, status or basis on the right, pale colors with dark text. Local shields-style SVGs are provided so READMEs do not depend on an outside service.

Not adopted:

- Gemini suggested hover cards for evidence. Evidence is shown in the open on each card instead, because hover-only content fails keyboard and touch users.
- Grok suggested a modal detail view. Plain links keep the page static and simple.
- Grok's example issuer and DID URLs were placeholders, so they were not used.
- Claude's example alt text used a 2025 date; real dates are used.

# Each model's answer

## Kimi (moonshotai/kimi-k3.2-flash)

Served model: `moonshotai/kimi-k3.2-flash`. Tokens: 416 in, 1062 out. Cost: $0.001399.

## 1. Badge taxonomy
- **Categories:** Contest Entries; Public Commitments (internal standards); Identity/Structure (self-reported facts); Research & Professional Identifiers; Per-Agent/Per-Bot (scope-limited). Keep identity facts separate from quality claims.
- **Required fields:** `id`, title, category, status, short claim (“what this means”), scope (repo/product/agent), verification type (`self-attested` / `automated check` / `third-party verified`), evidence URL, check date (`lastVerified`), issuer, criteria URL, expiry/review date where applicable.
- **Status vocabulary:** Contest: `upcoming`, `in progress`, `submitted`, `withdrawn`, `closed—not won` (only if applicable). Standards: `active`, `partial`, `paused`, `retired`. Avoid `certified` unless an external issuer certified it. Per-bot: `active`, `experimental`, `archived`.

## 2. Trust-signal best practices
- Make each badge falsifiable: specific claim, bounded scope, evidence link, date. “WCAG AAA automated checks” must specify rule set, tool, pages/routes tested, and known manual-check exclusions; automated checks alone do not establish full WCAG AAA conformance.
- Use explicit text badges: **SELF-ATTESTED**, **AUTOMATED**, or **EXTERNAL**. Never use checkmarks alone to imply verification.
- Heritage and disability status are personal disclosures, not authority credentials; do not combine them visually with technical quality seals.
- Prefer evidence links to permanent commit/release artifacts, CI runs, test reports, and changelogs over mutable homepage links.
- **Open Badges 3.0 / VC:** A minimal unsigned JSON-LD stub contains `@context` (Credentials v1 plus OB v3), `type: ["VerifiableCredential","OpenBadgeCredential"]`, `issuer` (URL), `validFrom`, `credentialSubject.id` (recipient identifier), and `credentialSubject.achievement` (`id`, `name`, `description`, `criteria.narrative`, plus `image` if used). Add `evidence` and `issuanceDate` only as applicable. Label clearly: **Unsigned preview—not a verifiable credential**. Do not claim verification without a valid proof; signed delivery requires an appropriate issuer key and VC Data Integrity proof. Do not embed unnecessary sensitive personal data in publicly hosted credentials.
- **shields.io:** Use `label-message` consistently: scope/claim left, state right (`wcag checks|AAA rules passing`). Use flat style, restrained semantic colors, and avoid `success` green for self-attested claims; use blue or neutral gray. Link badges to evidence, not image-only copies.

## 3. Accessible visual system
- Use white/pale surfaces, near-black text/symbol strokes, and dark 1.5–2px outlines. Verify text and meaningful icons at **4.5:1** (AAA small text is 7:1); check non-text boundaries at **3:1**.
- Encode status with icon + text + border pattern, never color alone: checkmark `active`, clock `in progress`, circle `upcoming`, pause `paused`, slash `retired`.
- Design at actual 20–32px badge/icon size; avoid tiny text inside SVGs, thin weights, long names, and decorative detail. Use HTML badges or accessible SVG `<title>`.
- Entire badge is one keyboard-focusable link with visible focus and descriptive accessible name; ensure non-link badges are not focusable.
- Alt text states claim and status, not appearance: “Self-attested: no secrets in repository; evidence linked.” Adjacent text may use `alt=""` to avoid duplication. Meet target-size guidance and support 200% zoom/reflow.

## 4. Anti-patterns
Badge inflation; repeating one claim across several seals; “winner” styling for mere submission; laurels/trophies for entries; checkmark certification language; implying WCAG certification, government endorsement, audit, security guarantee, or external backing; implying heritage/disability status validates technical quality; stale checks; per-bot badges implying capabilities not scoped to that bot; burying caveats in hover-only tooltips.

## 5. Top 3 recommendations
1. Ship an evidence-linked schema first, with mandatory `verificationType`, scope, and `lastVerified`.
2. Use plain-language status text and self-attestation labels above decorative artwork.
3. Display only a few highest-signal badges by default; group standards, contest entries, and agent-specific claims into separate, keyboard-accessible sections.

## Claude (anthropic/claude-haiku-5.5)

Served model: `anthropic/claude-haiku-5.5`. Tokens: 564 in, 2752 out. Cost: $0.001432.

## 1. Badge taxonomy

**Three categories, kept separate:**
- **Contest entries:** a record of participation, not a result.
- **Standards badges:** the founder's internal practices, published as commitments.
- **Agent badges:** one per bot or agent, scoped to what that agent does.

**Required fields for every badge:**
- `id` (stable, unique, never reused)
- `category`
- `name` (plain language)
- `description` (one sentence on what it asserts)
- `status` (see vocabulary below)
- `basis`: `self-attested`, `automated-check`, `third-party-verified`, or `reproducible` (anyone can re-run it)
- `evidence_url` (repo, CI run, ORCID record, or changelog entry)
- `as_of` (ISO 8601 date the claim was last true)
- `issuer` (Freedom Angel Corp, or the agent's name)

**Status vocabulary (closed set):** `upcoming`, `in-progress`, `submitted`. Add `withdrawn` or `retired` only as history, never as a live state. Do not add "won," "accepted," or "certified" unless a third party issued that outcome, and then cite it.

## 2. Trust-signal best practices

- **Honesty:** each badge states what was checked, by whom, and when. "Automated WCAG AAA checks pass on the listed pages (date)" is accurate. "WCAG AAA compliant" is not, because automated checks do not establish conformance.
- **Verifiability:** every badge links to its evidence. The reader should be able to resolve the link and reach the same conclusion.
- **Labeling:** show `basis` visibly on every badge. Self-attested and verified badges must look different (see section 3).
- **Identity-based badges** (heritage, disability, neurodivergent-friendly, researcher identity): present these as self-described, opt-in statements. Keep them out of the verified tier. The ORCID badge can be verified by resolving the ORCID iD. The Colorado C-Corp badge should link to the state filing record only if the founder chooses to publish it.
- **Open Badges 3.0 / W3C VC stub (unsigned):** minimum fields:
  - `@context`: `https://www.w3.org/ns/credentials/v2` and the OB 3.0 context URL
  - `type`: `["VerifiableCredential", "OpenBadgeCredential"]`
  - `issuer`: `{id, name}`
  - `validFrom`
  - `credentialSubject.achievement`: `{id, type: "Achievement", name, description, criteria}`
  - No `proof` yet. Label the file "unsigned, self-attested" until signing keys and a verification method exist.
- **shields.io:** use `label` and `message` with `style=flat`. Set `message` to the status word. Use named colors or hex consistently. Shields badges are display artifacts, so do not treat them as credentials.

## 3. Accessible visual system

- **Backgrounds:** white or pale neutral.
- **Text:** at least 4.5:1 contrast (WCAG 1.4.3). Non-text outlines and icons: at least 3:1 (WCAG 1.4.11), and your 4.5:1 target exceeds this.
- **WCAG AAA:** apply it to the page itself. Document the checks performed.
- **Color is never the only signal.** Pair each status with a shape and a word:
  - `upcoming`: ○ outline
  - `in-progress`: ◐ half-fill
  - `submitted`: ● filled
  - Add a distinct border pattern for self-attested vs. verified.
- **Colorblind safety:** test with a deuteranopia/protanopia simulator. Avoid red/green pairs for status.
- **Small-size legibility:** minimum 12px text at badge scale. Do not rely on thin strokes below 2px.
- **Keyboard access:** each badge is a focusable element (`<a>` or `<button>`) with a visible focus ring of at least 2px. No hover-only information.
- **Alt text:** describes status and basis in words, e.g., "Contest entry, submitted 2025-03-01, self-attested."
- **Motion:** respect `prefers-reduced-motion`.

## 4. Anti-patterns

- **Badge inflation:** many small badges that make the page look more credentialed than it is. Cap the count and remove weak ones.
- **Implied certification:** "certified," "approved," or "verified" for self-declared items.
- **Claimed wins or rankings** without a third-party source.
- **Stale claims:** no `as_of` date.
- **Gamified identity:** turning heritage or disability into collectible tiers.
- **Shield-only proof:** a shields.io image with no evidence link.
- **Color-only status** or low-contrast gray text.
- **Agent badges that overstate autonomy:** say "human-reviewed" only where review actually occurs.

## 5. Top 3 recommendations

1. **Single source of truth:** keep badges in one versioned JSON file that validates against a schema. Generate the page and the OB 3.0 stubs from it. Each record carries the fields in section 1, and CI rejects entries missing `basis`, `evidence_url`, or `as_of`.
2. **Two visible tiers:** "Verified or reproducible" and "Self-attested," with distinct borders and text labels, plus a one-line explanation of each tier at the top of the page.
3. **Accessible, honest cards:** build keyboard-operable cards using the status glyph-plus-word system, with descriptive alt text. Ship unsigned OB 3.0 stubs labeled as such, and add signatures only after keys and a verification method are in place.

## GPT (openai/gpt-6-luna)

Served model: `openai/gpt-6-luna`. Tokens: 333 in, 937 out. Cost: $0.000502.

## 1. Badge taxonomy

Use three clearly separated groups:

- **Contest entries:** contest name, entry status, relevant date, and public repository link.
- **Founder standards and attributes:** practices, affiliations, and self-described identity or credentials. Don’t present these as contest awards.
- **Agent badges:** identify the specific bot or agent and the capability or standard being described.

Every badge should carry: **title, category, issuer/claimant, status, date or “as of” date, evidence or criteria link, and verification label**. Add scope where relevant—for example, which repo, agent, or checks a claim covers.

Use a controlled status vocabulary: **Submitted**, **In progress**, **Upcoming** for entries; **Self-attested**, **Evidence linked**, **Third-party verified**, or **Expired** for claims. Don’t use “verified” without naming who verified what.

## 2. Trust-signal best practices

- State claims narrowly and make them checkable. For example, automated accessibility checks are not equivalent to full WCAG conformance; name the tool, scope, and date, and distinguish automated results from human review.
- Label claims prominently as **self-attested** or **third-party verified**. Link evidence where safe; avoid exposing private or sensitive material.
- Treat identity and heritage claims as voluntarily self-described, not credentials to be validated. Don’t infer or embellish them.
- **Open Badges 3.0 / W3C VC:** a minimal unsigned record may use a compatible JSON-LD structure with issuer, achievement, recipient or privacy-preserving subject reference, criteria, evidence, issuance date, and status. But without a valid proof/signature and verification method, it is **not a verifiable credential**—label it “unsigned metadata” or “badge record,” not “verified.”
- **Shields.io:** keep labels factual and concise (`status`, `submitted`; `license`, `MIT`). Use message text that doesn’t imply endorsement. Pick colors with sufficient contrast and don’t rely on color alone. Flat style is a suitable consistent default; link badges to supporting detail.

## 3. Accessible visual system

- Use white or pale backgrounds with dark, clearly outlined symbols. Aim for at least **4.5:1** contrast for text and icons; WCAG AAA text contrast is generally **7:1** for normal text and **4.5:1** for large text.
- Encode status with text and/or distinct shapes or icons, not color alone. Test in grayscale and common color-vision simulations.
- Ensure badge text remains legible at its rendered size; avoid tiny type, crowded labels, and meaning conveyed only by an icon.
- Make linked badges keyboard-accessible, with visible focus indicators and descriptive link names. Provide useful alt text for informative images; mark purely decorative icons accordingly.

## 4. Anti-patterns to avoid

- Inflating routine practices into awards, certifications, or independent endorsements.
- Showing entries as wins, or omitting “upcoming” and “in progress” qualifiers.
- Claiming “WCAG AAA” based only on automated checks, or “secure/no secrets” without stating scope and review date.
- Mixing self-attested, automated, and third-party claims without labels.
- Using official-looking seals, unexplained rankings, or badges with no criteria, evidence, or date.
- Publishing sensitive identity details or repository information unintentionally.

## 5. Top 3 concrete recommendations

1. Publish a short badge policy defining categories, statuses, evidence, and verification labels.
2. Give each badge a detail page or evidence link with scope and an “as of” date.
3. Test the page for contrast, keyboard navigation, screen-reader clarity, and mobile-size legibility before launch.

## Gemini (google/gemini-3.1-flash-lite)

Served model: `google/gemini-3.1-flash-lite`. Tokens: 348 in, 1051 out. Cost: $0.001664.

This advice is drafted for the static implementation of Audrey Walter-Evans’s showcase page.

### 1. Badge Taxonomy
To ensure machine-readability and clarity, every badge must share a schema.
*   **Categories:** `Lifecycle` (Contests), `Compliance` (Standards), `Provenance` (Identity), `Entity` (Agents).
*   **Required Fields:** `id`, `label`, `value`, `status` (or `level`), `date_issued`, `verifier` (URL or "self"), and `evidence_url` (deep link to repo/changelog).
*   **Status Vocabulary:** 
    *   *Lifecycle:* `Upcoming`, `Active`, `Submitted`, `Concluded`.
    *   *Compliance:* `Compliant`, `In-Progress`, `Exempt`.
    *   *Identity:* `Declared`, `Attested`.

### 2. Trust-Signal Best Practices
*   **Transparency:** Clearly separate badges into "Verified Third-Party" (e.g., ORCID, MIT License) vs. "Self-Attested" (e.g., Neurodivergent-friendly). Use a distinct visual marker (e.g., a shield icon vs. a circle) for third-party versus self-claimed.
*   **Verifiable Credentials:** Even if you aren't using a complex blockchain backend, structure your JSON metadata to mirror Open Badges 3.0. A minimal stub should include a JSON-LD context pointing to the standard or evidence URL.
*   **Shields.io Conventions:** Stick to the `[Label]-[Message]-[Color]` format. Use `flat` or `flat-square` styles for minimal loading. Reserve specific brand colors only for official entities (e.g., GitHub, ORCID). For self-attested badges, use a monochrome or neutral palette to avoid implying a false endorsement.

### 3. Accessible Visual System
*   **Contrast & Color:** Ensure text-on-background contrast is >= 7:1 (WCAG AAA). Avoid relying on color (red/green) for status; use shape icons (e.g., `✔` for compliant, `⚠` for in-progress) alongside text.
*   **Responsive Scaling:** Badges should be SVG-based. Set `viewBox` and `preserveAspectRatio` to ensure they scale without pixelation on mobile.
*   **Semantic HTML:** Wrap each badge in a `button` or `a` tag (if interactive) or a `div` with `role="img"` and a descriptive `aria-label`. 
    *   *Alt Text formula:* "[Label]: [Status] ([Evidence summary])."

### 4. Anti-Patterns to Avoid
*   **Badge Inflation:** Don't turn every minor task into a badge. Only badge achievements or standards that offer verifiable value to the user.
*   **False Certification:** Never mimic the visual style of a government or formal certification body (e.g., don't use red, white, and blue, or crest-like logos) unless you actually hold that certification. 
*   **The "Win" Trap:** Be careful with contest badges. Label them "Participant" or "Entry" rather than "Winner" unless verified. 
*   **The Authority Bias:** Do not suggest your self-attested "Neurodivergent-friendly" badge is an industry certification. Use language like "Adheres to Freedom Angel Corp accessibility guidelines."

### 5. Top 3 Concrete Recommendations
1.  **Implement Hover-Cards:** Use `aria-describedby` or a custom tooltip to show the `evidence_url` on hover. A badge without a link is just decoration; a link makes it a *signal*.
2.  **Standardize the "Evidence" Footer:** Each section of the page should have a tiny, persistent note: *"Badges marked with [Icon] are self-attested; badges with [Icon] are third-party verified."*
3.  **Adopt a "Changelog-as-Verification" strategy:** For standards like "No secrets in repo" or "Append-only ledger," point the badge URL directly to your automated CI/CD logs or the specific commit history. The badge is the claim; the link is the proof.

## DeepSeek (deepseek/deepseek-v4.1-flash-1214)

Served model: `deepseek/deepseek-v4.1-flash-1214`. Tokens: 363 in, 3865 out. Cost: $0.000237.

1. **Badge taxonomy**
- Three families: **contest-entry**, **trust/authority**, **per-bot/agent**. Every badge carries: `id`, `family`, `label`, `message`, `status`, `verification`, `issuer`, `issued`, `updated`, `evidence[]`, `version`, `alt_text`, `schema`.
- **Contest-entry**: contest name, entry title, status exactly `submitted` / `in progress` / `upcoming`, ISO 8601 status date, public canonical repo URL. Add lifecycle `draft/published/superseded/retracted`.
- **Trust/authority**: claim, scope/standard, evidence URL, verification level, reviewer, review date, limitations. Identity/context badges—Native Hawaiian family heritage, disabled founder—must say **self-described/context**, not credential; no medical detail. Link LICENSE for MIT; registry record for Colorado C-Corp; ORCID record for researcher—only if public.
- **Per-bot/agent**: agent id/name, role, human oversight, status `active/paused/retired`, last reviewed, logs/evidence, limits.

2. **Trust-signal best practices**
- Use separate fields: `self-attested`, `automated check (date)`, `third-party verified (verifier + evidence)`. Never use “verified” alone. Show a plain-language legend.
- Claims must be exact and scoped: “WCAG AAA automated checks” not “WCAG AAA compliant”; “Open Source MIT” only with LICENSE link; “No secrets in repo” = “scan passed [date], scope [repo]”; “human-reviewed” = who/what/date. State limitations.
- **Open Badges 3.0 / W3C VC minimal unsigned stub**: JSON-LD `@context` for OB3+VC; `type: ["VerifiableCredential","OpenBadgeCredential"]`; `id`; `issuer`; `issuanceDate`; `credentialSubject` + `achievement {id,type,name,description,criteria}`; `evidence`; **no `proof`**. Label “unsigned display stub—not a verifiable credential”; add `proof` only when actually signed.
- **shields.io**: `label-message-color`, `?style=flat`, URL-encoded, stable labels; put status text in the message; never rely on color. Prefer local SVG for static page; if using shields, provide alt text and accept external dependency.

3. **Accessible visual system**
- White/pale backgrounds; dark outlined symbols; text/symbols ≥4.5:1 (target 7:1 for AAA body text); non-text outlines ≥3:1.
- Encode status with **icon shape + text + pattern**, not color alone: submitted=document/check; in progress=half-circle; upcoming=clock; self-attested=document; automated=gear; third-party=external-link (not a seal unless real). Use colorblind-safe palette.
- Small-size legibility: SVG, 14px label minimum, 16px icon, 2px stroke, no gradients/fine detail; test at 16px and 200% zoom.
- Keyboard: badge links focusable, visible focus ring, no hover-only; status in DOM text. Alt text for linked badge = label + message + status + verification + date; decorative icons `alt=""`. AAA semantics: headings, lists, focus order, reduced motion.

4. **Anti-patterns**
- Badge inflation; decorative seals; “certified/compliant/approved/winner/awarded” without third-party evidence; “WCAG AAA” from automated checks only; absolute “secure/no secrets”; identity badges as quality proof or pity framing; vague “human-reviewed”; per-bot reliability/safety claims; color-only/tiny/animated badges; fake OB3 proofs; hidden failures; badge count as proof.

5. **Top 3 recommendations**
1. Maintain one JSON/YAML badge manifest with required fields and controlled verification/status; render page, SVG, and JSON-LD from it—no hand-edited badges.
2. Add a visible verification legend and evidence links; use exact labels: self-attested, automated check (date), third-party verified (verifier+link); never “certified”; mark OB3 as unsigned display stub.
3. Ship an accessible SVG badge component with text+icon+pattern, 7:1 text, focusable links, descriptive alt; QA at 16px/200% zoom and screen reader.

## Grok (x-ai/grok-4.20)

Served model: `x-ai/grok-4.20`. Tokens: 507 in, 1822 out. Cost: $0.005054.

**1. Badge Taxonomy**

**Categories:**
- **Contest Badges**: Contest name, entry status, date, public repo link.
- **Trust & Authority Badges**: Founder-defined public standards (e.g. MIT Open Source, WCAG AAA automated, Append-only Ledger, No Secrets in Repo, Human-reviewed, Local-first, Colorado C-Corp, Native Hawaiian family heritage, Disabled founder, ORCID researcher).
- **Per-Bot/Agent Badges**: Individual badges for each deployed agent (model, version, capabilities, audit status).

**Mandatory fields (every badge):**
- `badge_id` (kebab-case slug)
- `category`
- `issued_by`: "Audrey Walter-Evans | Freedom Angel Corp"
- `issued`: YYYY-MM-DD
- `status`
- `evidence_url` (must be public)
- `description` (one sentence)
- `verification_type`: "self-attested" | "tool-verified" | "human-reviewed" | "third-party"

**Status vocabulary (strict):** `Upcoming`, `In Progress`, `Submitted`, `Achieved`, `Self-Attested`, `Tool-Verified`, `Human-Reviewed`.

**2. Trust-Signal Best Practices**

Ruthless honesty is the only viable strategy. Every badge must visibly declare its verification level. Never imply external certification.

Use **shields.io** conventions exclusively for the visual layer: flat style, `label`–`message` format, consistent color semantics. Examples:
- `License-MIT` `#006400`
- `WCAG-AAA` `#0055aa`
- `No-Secrets` `#334455`
- `Human-Reviewed` `#9c27b0`

**Open Badges 3.0 / W3C VC Compatibility:** Each badge links to a static `.json` file containing a minimal unsigned Open Badges 3.0 stub:
```json
{
  "@context": ["https://www.w3.org/ns/credentials/v2", "https://purl.imsglobal.org/spec/ob/v3p0/context.json"],
  "type": ["VerifiableCredential", "OpenBadgeCredential"],
  "name": "Append-only Ledger",
  "issuer": "https://freedomangel.org/issuer",
  "credentialSubject": { "id": "did:web:audreywe.com", "type": "AchievementSubject" }
}
```
Future-proof: leave space for proof object. Do not sign until you have proper key management.

Clearly label every badge as **Self-Attested** unless it carries verifiable third-party evidence (e.g. automated WCAG report link, ORCID record).

**3. Accessible Visual System**

- Pure white or `#faf9f6` (Native Hawaiian-inspired pale background).
- All symbols must be **dark outlined** icons (stroke ≥2px) achieving **≥4.5:1 contrast** on background.
- WCAG AAA compliant: 7:1 text contrast minimum.
- Status must never be conveyed by color alone. Use shape + text: circle (achieved), square (in progress), triangle (upcoming), plus explicit text label.
- Minimum icon size: 42×42 px at display size for legibility at small scales.
- All badges in a semantic grid with proper focus order. Each badge is a focusable card.
- Every image must have meaningful `alt` text: "Badge: WCAG AAA Tool-Verified. Human-reviewed automated checks passed. Evidence link."

**4. Anti-Patterns to Avoid**

- Badge inflation (more than 12–15 total is suspect).
- Implying certification ("Certified", "Approved", official-looking seals).
- Claiming contest wins before official announcement.
- Using green for self-attested items.
- Hiding evidence behind multiple clicks.
- Mixing verified and self-attested without clear visual hierarchy.
- Temporal bragging (badges that lose meaning over time).

**5. Top 3 Concrete Recommendations**

1. **Single Source of Truth**: Create a `badges.json` file that generates both the visual shields *and* the VC JSON stubs. One update propagates everywhere.
2. **Evidence-First Design**: Make the evidence link the primary action. The badge is secondary. Every Trust & Authority badge must link to either the public repo folder, audit report, or changelog entry.
3. **Modal Detail View**: Clicking a badge opens a clean modal showing the full metadata, verification type, exact evidence links, and a "Get VC JSON" button. This turns the showcase into a trust instrument rather than decoration.

Total design principle: **Maximum verifiable signal, minimum decorative noise.**
