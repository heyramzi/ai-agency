# Exemplars

Read when writing or healing a skill's `references/exemplars.md`, or when a skill's output keeps
coming back generic. Every skill ships one (The author, 18 Dec 2026: "every skill or agent we have
needs real life high success examples", TSK-4815). An agent gets them through the skills it
preloads, so it needs no file of its own.

A rule tells a session what to avoid. An exemplar shows it what good looked like, and what it
earned. Without one, a draft drifts toward the average of everything the model has read, and
that average is the slop the skills fight.

## The bar

An entry gets in only when all 4 hold:

1. **It happened.** A real piece by a named maker: a page, an ad, a deck, a video, a repo, a
   commit, a support chat, a training plan. Never a made-up one or a "typical" example.
2. **It won, and somebody measured it.** A public number with its source: revenue, conversion
   lift, CTR, views, signups, installs, stars, downloads, a rank held, an award, a deal closed. "Widely
   praised" isn't a number. A number only the maker claims is labelled `(self-reported)`.
3. **The link resolves.** Fetched today with `curl -sL -A "Mozilla/5.0" -o /dev/null -w '%{http_code}'`
   and got a 200, or read through the `browser` skill. A dead page goes through
   `web.archive.org/web/2026/<url>`, and that archive link is the one written down. Read
   the archive with curl too: WebFetch refuses web.archive.org outright (TSK-4815).
4. **It matches the skill's job at our scale.** At least 2 entries per file come from a company
   or creator under 50 people, because a Stripe page that works on Stripe's brand alone teaches
   nothing a solo agency can copy.

Our own measured wins count first: search `qmd`, `company/`, `wiki/` and the ticket board for a
post, page, email or app that beat its baseline, and cite the ticket or file. In a skill that
`publish-public.mjs` ships to `ai-agency`, wrap each of our own entries in ``, so client data and internal paths stay home.

A skill that drives a tool (a bank CLI, the ticket board, Amazon support) takes the best public
practice for that job, with proof it worked. That means a documented A-to-z claim that got its refund,
a commit style a big project enforces, or an issue template behind a fast triage time.

## Where to look

| Job | First sources |
|---|---|
| Pages, ads, emails, decks, proposals, case studies | unfairly.ai/steal (3,744 pieces by type; pages are public, its MCP is `https://mcp.unfairly.ai/mcp`), Meta and LinkedIn ad libraries, Really Good Emails, growth.design, GoodUI's tested patterns |
| Visual design, social creatives, reports, ebooks | pineable.com, Dribbble shots with view counts, Apple Design Award winners |
| Video, Shorts, thumbnails | the channel's own top videos by views (`yt-dlp --print view_count`), 1of10, vidIQ outlier lists |
| SEO, GEO, ASO | pages ranking top 3 today for the term, AppFigures and Sensor Tower public reports |
| Code, Swift, tests, security | repos with stars and a named practice (the Swift compiler, Point-Free, Ghostty, SQLite's test suite), Apple sample code, postmortems with a measured fix |
| Ops, finance, personal admin | published playbooks with a result (Basecamp's Shape Up, a running plan behind a race time) |

## The file

`references/exemplars.md` in the skill, 5 to 8 entries, under 200 lines. A job the world rarely
measures in public (a meeting recap, a contract flow, a sound choice) may hold 3 or 4, ending with
a `## Gaps` line that names what was searched and what to log so our own number can fill it. A
weak entry padded in to reach 5 is worse than a short file: 7 of the first 40 files stopped at 4
rather than cite an unsourced blog figure (TSK-4815). The skill's body links
it from the step that drafts or judges, with the condition: "Before the first draft, open
`[exemplars.md](references/exemplars.md)` and name the entry this draft is closest to."

```markdown
# Exemplars: <skill>

Open before the first draft of <what the skill makes>, and when judging one.

## <Piece> (<maker>, <year>)

- Source: <url> (checked <date>)
- Result: <the number>, per <where the number comes from>
- Why it worked: <the mechanism, 1 to 3 lines>
- Steal: <the move, written as a check a draft passes or fails>
```

One optional last entry, `## Flop: <piece>`, is a measured failure with the same 4 fields. The
"Steal" line is the part a session uses, so it's a check like "the headline names the reader's
current tool", never "be clear".

## Healing

When a skill's output wins or flops with a number (a post's views, a page's conversion), its
next heal adds that as an entry and drops the weakest one. A dead link gets its archive copy.
