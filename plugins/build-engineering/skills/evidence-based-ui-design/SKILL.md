---
name: evidence-based-ui-design
description: Design and build distinctive, accessible, science-based UIs instead of generic AI-looking apps. Use when building or restyling any web or app screen, landing page, dashboard, or design system, or when the user says make it beautiful, modern, sleek, less generic, or polished, or asks for a UX or UI review. Runs product contract, tokens, aesthetic direction, science rules, build, then render-and-critique.
---

# Evidence-based UI design

> **Muse.** Read `adapters/muse.md` before the first step. It maps this skill's tools to Muse and adds run rules for Muse's known failure modes.

Models fill every unstated design choice with the most common one. That is why vibe-coded apps look alike. Leave nothing unstated. Spend boldness in one place. Prove it with a screenshot.

## 1. Write the product contract (before any pixels)
Answer in 6 lines. If the user did not say, infer and label `Assumed:`.
- **User:** who, skill level, emotional state (e.g., anxious owner, not an accountant).
- **Job:** the one question this screen answers in under 5 seconds.
- **Primary action:** one verb + object (`Connect your bank`, not `Get started`).
- **Real content:** actual numbers, names, dates. Never lorem ipsum or vanity stats.
- **States:** empty, loading (>1 s), error, success, long text.
- **Category norms:** what layout users expect here (keep these; distinctiveness goes into style, not navigation).

## 2. Set tokens
- 4–6 colors as hex or OKLCH: ink, paper, line, muted, ONE accent, status colors with meaning.
- 2 type roles max (display + text). Pick from the subject, not from habit. Tabular figures for numbers.
- Spacing scale on 4 or 8 px. One radius. One shadow or none.
- Write them as CSS variables first.

## 3. Choose a direction from the subject
Name a real reference and why it fits: e.g., "Swiss poster × bank statement" for a cash app; "weekly newspaper briefing" for a digest; "Linear-style dense tool" for operators; "calm wellness app" for anxious users. Offer 3 distinct directions in one reply when the user has no preference, then build the chosen one.

## 4. Apply the science (non-negotiable rules)
| Rule | Why |
|---|---|
| The answer and primary action appear in the first viewport, top-left reading path. | 50 ms first impressions; F-pattern scanning. |
| One primary action per view. Recommend a default. | Hick–Hyman law; choice overload in context. |
| ≤ 4 key numbers or options at once; chunk the rest; hide advanced items. | Working memory ~3–5 chunks; progressive disclosure. |
| Group with spacing and alignment before boxes. Not every block is a card. | Gestalt proximity/common region; less extraneous load. |
| Color carries meaning (status, action) — one accent, never decoration. | Preattentive pop-out works only when rare. |
| Body text ≥ 16 px, ≤ ~65ch per line, line-height 1.4–1.6. Light mode default for reading. | Legibility; positive polarity. |
| Contrast ≥ 4.5:1 text, 3:1 large text and UI parts. Visible focus not hidden by sticky bars. Targets ≥ 24×24 CSS px (aim 44+ on touch). Alternatives to drag. | WCAG 2.2 AA; Fitts's law. |
| Feedback within 0.1 s; skeleton past 1 s; progress + cancel past 10 s. | Response-time limits. |
| 2–3 purposeful motions; honor `prefers-reduced-motion`. | Vestibular safety; attention. |
| Simple and familiar layout, distinctive voice and type. | Complexity + prototypicality drive appeal. |
| End flows with a clear confirmation and next step. | Peak-end rule. |

## 5. Ethics: design for the user's benefit
- Defaults = what most helps the user. Make change and cancel easy.
- Show honest progress toward the user's goal; no fake urgency, scarcity, confirmshaming, hidden costs, pre-checked upsells, or roach-motel cancel.
- Support autonomy (choice), competence (clear feedback, mastery), relatedness. Avoid guilt streaks.
- Say plainly what you can't do with their data.

## 6. Avoid current AI clichés (refresh this list; slop moves)
Inter/Roboto/Arial by default · purple/indigo gradients · gradient text · glow buttons · blurred orbs/aurora · glass panels over busy backgrounds · three identical emoji-icon cards · vanity stat strips (10K+, 99.9%) · sparkle "AI-powered" pills · ALL-CAPS tracked eyebrows · middle-dot metadata · arrows on every button · cream + serif + terracotta "tasteful" kit · near-black + acid green · nested cards · huge radius everywhere · soft grey drop shadows on everything · "Unlock / Seamless / Next-generation" copy.

## 7. Copy
Use the user's words. Specific verbs (`Save changes`). Same verb through the flow. Headline states the answer or the user's question. Errors say what happened and how to fix it, without apology theatre.

## 8. Build, render, critique (required)
1. Build with tokens. Semantic HTML, labels, alt text.
2. Screenshot at 1440 and 390 wide (headless Chrome or Playwright).
3. Critique against the contract: Is the job answered in 5 s? Is anything generic? Is boldness in one place? Contrast/targets/focus pass? Remove one decoration (Chanel rule).
4. Fix the top 3 issues. Re-render. Show the user before/after screenshots.

## Prompt template
```
Build [screen] for [product].
User: [...]. Job: [...]. Primary action: [...]. Real data: [...]. States: [...].
Tokens: [hex list]; type: [display] + [text], tabular numbers; 8-pt spacing; radius [n]px; [shadow rule].
Direction: [named style] like [reference], because [subject link]. Boldness goes into [one element].
Rules: one primary action; answer in first viewport; color only for meaning; WCAG 2.2 AA (4.5:1, 24px targets, visible focus); reduced motion; ≤65ch.
Avoid: [5–8 current clichés].
Then render at 1440 and 390, critique against the brief, fix the top 3 issues.
```

## Helpful tools
A frontend-design skill; Impeccable (`npx impeccable install`: critique, audit, polish, bolder, quieter); Figma MCP (`https://mcp.figma.com/mcp`) for real tokens/components; shadcn MCP for accessible primitives. Verify any skill with your own side-by-side screenshots.
