---
title: "The Dark Arts of Web Automation: Teaching Agents to Use Websites Like Humans"
speaker: ["Corey Gallon"]
company: Rexmore
date: 2026-08-14
url: https://www.youtube.com/watch?v=26RtyAm9y_Q
batch: "Enterprise Agent Projects & Verification"
format: talk + demos (~21 min)
tags: [browser-automation, cdp, cli-vs-mcp, sense-act-verify, trusted-input, captcha, deterministic-plus-agent, ethics]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Agent Projects & Verification]]

# The Dark Arts of Web Automation — Corey Gallon (Rexmore)

Coverage (audit 2026-11-07): all 492 caption segments, 0:01–21:19, read end to end from the saved JSON. On purpose, this note summarises the bot-check challenge segment (12:16–19:23) at the architecture level and doesn't restate step-by-step bypass techniques. That is an editorial choice, not a source gap.

## TL;DR
- Premise: "A CDP browser is just like a meatag with a mouse" (caption for "meatbag"). Clicks and keystrokes sent through Chrome DevTools Protocol input travel the same path as a human's.
- Three ingredients:
  1. **A CLI, not MCP.** He cites an Arize AI study: both succeed "roughly 83%" of the time, but MCP took "71 round trips and 8 minutes" vs "seven turns" and under a minute for the CLI. He also cites Anthropic saying the CLI can be "75 times cheaper" (secondhand). A CLI sequence can be replayed without a model.
  2. **CDP** via his Python tool **Chrome Agent**. CDP has 57 domains, but only the "digital senses" matter: see (DOM, accessibility tree, screenshot), hear (network, console) and operate (click, keys, navigation).
  3. **A loop on a ladder.** Sense → act → verify, where verification uses a *different channel* (check the network or screen, not the click result). When the loop won't close, climb the meatbag ladder (captioned "meatag ladder"): rung 1, a synthetic JS click; rung 2, trusted CDP input; rung 3, human-like motion and vision. Climb only as high as needed, then write the working path down as code or a skill.
- Demos (on his own infrastructure and accounts, "upon the advice of council" (sic)):
  - Outlook bulk personalized email at rung 1. The web UI is a "permissionless API" when Office 365 API registration needs admin approval.
  - A parody "Demazon" add-to-cart where untrusted clicks are silently dropped, so rung 2 is needed.
  - Bot-check challenges (he demos Cloudflare Turnstile, a text CAPTCHA, a slider puzzle and reCAPTCHA v2). The architectural point he draws: deterministic code drives the browser at machine speed, and the agent is called only for the step that needs "eyes and a brain" (vision), because timed rounds expire if a model round-trips on every click. This note doesn't reproduce the per-challenge techniques.
- OpenAI sent a warning that it might ban his account during preparation, then "rescinded" it ("rescended" in captions).

## The problem
Pages "fight back" against non-human input ([1:05](https://youtu.be/26RtyAm9y_Q?t=65)).

## Solution architecture
```mermaid
flowchart LR
  S[Sense: DOM / a11y tree / screenshot / network] --> A[Act: one move]
  A --> V[Verify via different channel]
  V -->|closed| W[Write path down as code/skill]
  V -->|page fights back| L[Climb ladder: 1 synthetic → 2 trusted CDP input → 3 human motion + vision]
  L --> S
  W --> R[Replay deterministically at machine speed; agent only for vision steps]
```

## Additional source detail (audit)
- CDP is the protocol behind the F12 DevTools panel. Its 57 domains change often, and he groups them into eight buckets to make them easier to remember ([4:06](https://youtu.be/26RtyAm9y_Q?t=246)–[5:06](https://youtu.be/26RtyAm9y_Q?t=306)).
- Chrome Agent also makes it easy for agents to write code that replays CDP interactions ([4:30](https://youtu.be/26RtyAm9y_Q?t=270)).
- The Outlook demo runs a captured program, "whether it's 20 emails or 200", while the agent writes only the personalised content ([9:13](https://youtu.be/26RtyAm9y_Q?t=553)–[10:13](https://youtu.be/26RtyAm9y_Q?t=613)).
- In the "Demazon" demo, an imagined page log shows every untrusted click failing and the trusted ones going through. The on-screen cursor is drawn programmatically for viewers; it isn't his mouse ([12:16](https://youtu.be/26RtyAm9y_Q?t=736)–[12:40](https://youtu.be/26RtyAm9y_Q?t=760)).
- He calls the challenge solver "a repeatable, reliable solution now" (his claim, no figures), and says the takeaway is the engineering method, not the challenges ([19:23](https://youtu.be/26RtyAm9y_Q?t=1163)–[20:00](https://youtu.be/26RtyAm9y_Q?t=1200)).
- Close: Chrome Agent installs from the Python ecosystem, "or frankly build your own", and "I'm not here shilling a product" ([20:39](https://youtu.be/26RtyAm9y_Q?t=1239)–[21:00](https://youtu.be/26RtyAm9y_Q?t=1260)).

## Numbers (speaker claims, partly secondhand)
- 83% success for both; 71 round trips/8 min vs 7 turns/<1 min (Arize study, [3:10](https://youtu.be/26RtyAm9y_Q?t=190)); "75 times cheaper" (Anthropic, as cited); 57 CDP domains ([4:12](https://youtu.be/26RtyAm9y_Q?t=252)).

## What failed / tried first
- Synthetic JS clicks on bot-protected pages are silently ignored.
- Model-in-the-loop on every click is too slow for timed challenges.

## Lessons
- Deterministic code handles the driving, and the agent handles only the "eyes and a brain" steps.
- Explore once, then automate forever.
- Verify through an independent channel.

## Quotes
- "climb only as high as the page forces you to" ([20:22](https://youtu.be/26RtyAm9y_Q?t=1222))
- "You figure it out once and you do it forever." ([20:22](https://youtu.be/26RtyAm9y_Q?t=1222))

## Tools and companies
Rexmore, Chrome Agent (Python), Chrome DevTools Protocol, Arize AI (study), Anthropic (cited), OpenAI/Codex, Outlook/Office 365, Cloudflare Turnstile, reCAPTCHA v2, an MT/text CAPTCHA, a slider puzzle vendor (captioned "Lemon", uncertain), Amazon (parodied as "Demazon").

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** sense–act–verify with cross-channel verification and record once and replay deterministically are broadly useful.
- **Boundaries:** the speaker framed the demos himself. He showed them only "on infrastructure that I own and accounts that I operate" on legal advice, and OpenAI warned (then withdrew the warning) about his account during preparation. Our own operating rule is unchanged: we don't route around site protections or CAPTCHAs, so the challenge demos are background, not a method we use.
- **Software factory:** the CLI-over-MCP replay argument matches Airbyte's CLI lessons in [[Enterprise Readiness & Agent Costs]].
- **Personal brand:** a provocative talk; cite it carefully.
- **Founder:** the web UI as a "permissionless API" is a real enterprise pattern, but it's fragile.

## Key concepts
[[Chrome DevTools Protocol]] · [[Sense-act-verify loop]] · [[Trusted vs untrusted input]] · [[Record once replay forever]] · [[CLI vs MCP]]

## Open questions
- What are the Arize study's methodology and task? (not described)

## References
- Talk: https://www.youtube.com/watch?v=26RtyAm9y_Q
