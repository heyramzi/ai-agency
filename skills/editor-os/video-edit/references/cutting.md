# Cutting a take: coach, cut, reorder, close the air

## Contents

[Coach first, long-form only](#coach-first-long-form-only), [The CLI cuts](#the-cli-cuts),
[The local route cuts](#the-local-route-cuts),
[The cut list](#the-cut-list), [Reorder](#reorder), [Close the air, last](#close-the-air-last),
[Done when](#done-when), [The coach's 9 steps](#the-coachs-9-steps)

Open this for passes 1 to 3: before the cut (coaching), the cut itself, reordering, and the gaps. Dressing the cut (shots, layouts) is [sequencing.md](sequencing.md) and.

## Coach first, long-form only

The raw take is the only moment the evidence of how the speaker records still exists (restarts, abandoned openings, a block he talked himself out of). Cut first and it's gone. A Short skips this: it's one argument.

It answers one question: **what should be different in the next recording?** It doesn't grade fidelity to the script (a take that leaves the page is often the strongest), and it isn't a cut list. Drift counts only when it cost something measurable: a promise never paid, an ask moved out of the last 20 seconds, a number with no artefact, a block that ended on a sentence while the board stayed the same.

- The report leads with exactly one habit, with the seconds it cost here and where it last appeared. 8 notes get read once and change nothing; one habit is checkable on the next video. The rest goes under "Also seen", unranked.
- Listen with the picture off, once. Bored means long sentences and flat delivery (next take: shorter sentences, energy on the verbs). Can't keep up means he compresses past comprehension (leave air after each number and term). Watching hides both.
- Workflow: find the plan, read it, read the raw take, measure, align plan to take, run the checks, score the writing, write the ledger row, render the page, open it. Commands: "The coach's 9 steps" below. Never `POST` the plan endpoint; no number in the report is estimated.
- Page order: last time's habit and whether it's fixed; writing score x.x/10 with 10 lines and quotes; the one thing; the take in numbers; plan against take (planned, delivered, verdict); what the drift cost ("nothing" is a good result); strategy checks with sources; also seen. Checks and score: [checks.md](checks.md).
- A dropped block isn't a fault (half were dropped for a better route; ask what depended on it). **Restarts are a cost in seconds and say nothing about quality** (40 restarts and a clean argument beats 4 and a muddle); they only become the one thing when they cluster on one block across 2 recordings, which is preparation. Then prescribe a recovery move, never "prepare more": open on the one-sentence line `video-script` asks for and come back to it. First run: 74 spans, 19:46 of 56:38 (34.9%) off a plan 1,100 words under its floor. Source: Joseph Tsar, `How To Never Ramble When You Speak`, 31 Aug 2026, unmeasured.
- Score from the table, never beside it (7 of 10 lines are doctrine checks), and check the ask placement before the word count: the ask rule beat it 3 to 5x.

## The CLI cuts

The CLI needs no AI credits, clipboard or browser.

```bash
cd <the CLI directory>
bun run descript script <project> <comp>                 # script with cuts, speeds, cards, markers
bun run descript cut <project> <comp> --from "<words>" [--to "<words>"] [--in "<paragraph>"] [--nth N] [--dry]
bun run descript restore <project> <comp> "<cut words>"
bun run descript speed <project> <comp> 1.1 --from "<words>"
bun run descript verify <project>                        # open it and prove it still draws
bun run descript undo <project> [steps]
```

A cut splits the paragraph; the removed half carries `isBlocked: true` (struck through, reversible), snapped to word boundaries off the alignment. `--dry` prints seconds and words and is a word-level clock the SRT lacks (use it for a clip's landings, never character interpolation). Dry-run only when you need that clock or a target might not resolve; otherwise write and read back on a fresh dump. Each dry run reloads the whole document, and on a 69-minute project a run stalled on them.

- The needle matches case-insensitively as a SUBSTRING (`--from "So"` lands inside `also`): the `text:` each step prints is the only proof. A repeating needle is refused (`euh` in 14 paragraphs needs `--in`); `--in` narrows and stops, so `--nth` picks which (without it a filler loop converges at ~60% and looks finished). A needle can't cross a paragraph break (put `\n` where one sits), can't start with `, ` (the gate refuses "holds 1 word(s) its seconds do not": start at the space before the word), and can't cut a stub glued to its word (`G-it's`: leave it). A whole-paragraph cut needs the tau's full text, newlines included.
- ANY editor tab open merges its copy back over your writes, and the reverted document reads healthy (42 cuts read back right and were all live on the next dump). Ask for the project closed, then prove it on a FRESH dump: `bun run descript doc <project> --out after.json; python3 scripts/prove_cuts.py after.json needles.json` (exits 1 while a needle is live). After any `--anyway` write, recount the struck spans.
- Repair the alignment before the cut, or the cut is fiction. A transcript can carry right words over wrong times (one transcript had 4,334 of 7,014 words under 11 ms). Pass 1 there reported 0.05 to 0.2 s for 30-character spans; repaired, 100 needles read a median 5.6 s, 668 s total. A cut whose seconds don't match its words is the alarm. A duration drop much larger than the characters cut means missing content.
- After `gaps close`, a needle can't cross the tau splits it made: write a second batch as per-tau pieces with `in` on any needle under 60 characters. **Cutting after stamping strands every card whose anchor tau the cut blocks** (25, both CTAs; `layout cards` prints `-`; only `--split` places a new live card). Cut first.
- No verb for it? The clipboard carries the edit and ships Ignores: [clipboard.md](clipboard.md). A pass the CLI can't do is a verb to write.

On Tella every cut goes through `editor-os tella`, never a scratch script. Each verb works on one clip (`--clip <id>`, needed only when the video has several), takes a project folder or a video id, and reads the clip back:

```bash
editor-os tella words <project> [--clip <id>]                    # index, start ms, end ms, word: the input for picking cuts
editor-os tella cut <project> --words 262-269,301-305            # cut-by-transcript; a kept word the edge snap took is given back
editor-os tella trim-silence <project> [--over 1.2] [--to 0.5]   # each pause between kept words over --over comes down to --to
editor-os tella duplicate <project> --clip <id> [--brand <id>]   # copy, then the house crop and the brand's look on the copy
editor-os tella restore <project>                                # undo the last cut, trim-silence or place from tella/cuts.before.json
```

`cut` prints every join Tella flags: a clipped word (speech runs into the cut) with the words that would land it on a pause, or a scrap of sound left. Listen to each. A `Warning:` line means the cut landed but a kept word the edge snap took won't come back (Whisper timed it inside a cut word, like "et" inside "créé"): it prints the restore and re-cut that keep it. `restore` undoes only the last edit, so restore before the next `cut` when one went wrong.

## The local route cuts

The transcript runs on the person's Mac, a few seconds a take, and nothing leaves the machine.
The tool checks every take: speech with no words under it is heard again on its own, and if it's still
empty the take stops there, so a cut never lands mid-word.

- `editor-os retime <name> [--respell Cloud=Claude]` re-transcribes and runs that check. Run it
  before the first cut of a take. When it stops, it lists each time range: ask the person what they
  said there, never guess the words. A `--respell` of one word rewrites it everywhere, so a real
  "cloud" turns into "Claude" too. For a phrase whisper mishears, name both words
  (`--respell "Commit drive=Comment drive"`): it matches only that sequence and keeps the word times.
- `editor-os respell <name> --at "<first words>" "<from>=<to>"` fixes one saying and nothing else, like
  `--at "the Claude" "Claude=cloud"`. It fails when `--at` is said twice, so add words. A later `keep` or
  `tighten` leaves it; a `retime` hears the take again, so pass the respells to it too.
- `editor-os keep <name> 4.4-12.4 18.8-22.7 ...` keeps those source spans in one save, each edge
  snapped to the pause next to it. It replaces the whole range list: pass every range, never just the one you
  changed (one range collapsed a Short to its last 7.5s, twice). Make one save, not eight.
- `editor-os tighten <name>` trims the dead air left inside kept ranges. Scenes follow their words
  through `keep` and `tighten`, layouts kept; run `tighten` again to realign an older cut.
- In run-on speech a word's end is the next word's guessed start, 0.1 to 0.2s early. An end with no
  pause near is heard to the next word instead; a start isn't (a breath reads as no word), so listen to any "left as given".

Nothing is clean until `verify` and `cutcheck` pass: [checks.md](checks.md#the-local-cut-checks).

## The cut list

Pass 1 is a deterministic Python script and pass 2 is AI that interprets, like a real editing workflow.
Both run on every take, whoever cut pass 1: a take with only pass 1 done isn't part-done, the expensive half hasn't started.

### Pass 1: the wreckage (mechanical)

```bash
python3 scripts/candidates.py doc.json --comp "<name>"       # every candidate
python3 scripts/candidates.py doc.json --check needles.json  # what the list doesn't cover
```

Reports **repeat runs** (any 3-word run twice within 400 characters) and **truncation marks** (`--`, `...`, stumps of 1 to 3 letters).

On Tella there's no doc.json: pass `<project>/edit.json` instead. Each candidate prints the span `editor-os drop <name> <from-to> ...` takes, `--check` with no needles reads what edit.json already drops, and `editor-os cutcheck <name>` reads every seam from the words, since Tella renders nothing here. To read the words around a span before dropping it, `python3 scripts/editwords.py <project>/edit.json 2018 2032 903-916` prints each window's raw words with their start, a dropped one in brackets, so no scratch reader is needed. A candidate printed `RESTART` is a second try within about 10 s of the first, after a pause (the speaker stopped and began again): read every one first and cut it unless it adds something (LMNP left "il va falloir que j'aie fait ma déclaration / il va falloir avoir fait la déclaration guichet unique" in among 74 look-alike candidates). After a `drop`, `editor-os place <name> --cuts-only` sends the cuts alone, then `place <name> --titles-only` resets the titles and chapter markers, which a cut never moves. A `drop` snaps a span's edge past a word that touches the one before it, so "and I'm not gonna demo..." left "and And" and "I think" left "I" (12 Nov 2026): read every seam with `cutcheck` after the drop, and drop a stray word on its own.

- The last attempt is the keep, always.
A retake can share only its opening and an idea, not its words: "Et il y a toutes les sources juridiques, les règles de la CGI, euh les lois..." then "Et puis il y a toutes les règles dans un onglet..." (LMNP, 3 Dec 2026) is one retake, and a search for repeated word runs misses it. So read every pair of sentences within 30 s that open the same way (the first 3 or 4 words) or say the same thing, and cut the earlier one whole. A brief for a retake pass points the agent at this section; it never swaps in its own repeated-words search (the LMNP pass did, missed paraphrases and spliced heads onto tails).
Span runs from the first attempt to the START of the last; a stump isn't an attempt, so the span stops at the last COMPLETE one. **Never splice one attempt's head onto another's tail** (one cut shipped attempt 2's head on attempt 4's tail, 3 paragraphs cut, sentence still wrong).
- Search the JOINED script, never block by block: Descript breaks at the pause before a restart, so the restart sits in the next paragraph (one script's 41k characters: 99 repeat runs vs 40, 37 crossing a break). A span over 3 paragraphs is 3 needles; `--check` subtracts every needle from each block and prints what's live.
- Every candidate is a needle or a one-word dismissal. On M0 L1 the shipped list left 16 uncovered, and 10 of those were real (a 4-attempt opening, `This is not a sales pitch` 6 times). Dismiss anaphora and deliberate emphasis. Dismiss lists that share an opener too. Leave small stutters (`s- `, `add-- `) whose clean needle is ambiguous.
- A candidate list handed over as needles cuts lists as retakes (187 of 317 joins broke). Claude reads it and writes a `cutspec.py` spec (`--help` has the method), then `seams.py` reads every join. **Merge candidate SPANS before writing needles**: a truncation's `at` is the mark, its text starts ~60 characters earlier, so overlapping candidates have distinct `at`s and the second needle dies on "No live script match".
- A sweep that cuts a false start can take the connector the good take needed ("s'adapter modèle le plus optimisé"): `restore`, then a second `cut` inside the restored words.
- Glossary: `--typos` (`scripts/typos.example.json`; the internal list is `typos.internal.json`) fixes product names (`Hyper Frame` to `HyperFrames` and `Cloud Code` to `Claude Code`). **A key that's an ordinary word rewrites correct speech** (`"ski": "skill"`, `"School": "Skool"`, both pulled the day written): test new keys on ordinary prose.

### Pass 2: the meaning (read, dispatched)

Delete the sentence, read its 2 neighbours, name what the viewer lost; nothing lost is a cut. A digression is well-formed, so no score finds it. Dispatch one Sonnet subagent over the WHOLE live script (a callback over a split is invisible), reporting **50 paragraphs at a time** so each chunk is applied while it reads on (one pass went 18 silent minutes on 308 paragraphs).

What goes: **announcements** ("If you see yourself in one of these bullet points..."; not when it cues a visual), **second utterances of one idea** (keep the strongest), **hedges and disclaimers** (once is positioning), **digressions** (rationale that justifies a choice stays), and **the speaker** (every sentence whose subject is the person on camera: write the viewer sentence carrying the same information; none exists, cut it). `restate.py` is the backstop that runs after the pass (`python3 scripts/restate.py doc.json --check needles.json`). A flag points at a paragraph and gives no verdict on a sentence: read it down to the clause (one steering way is the teaching, two is padding, the simile padding on the padding). List every pass-2 cut in the run report.

**The brief, verbatim.** Write live paragraphs to a text file, one per line prefixed `[<index>] `, newlines inside shown as ` ⏎ ` (`restate.py` shares the loader). Put this above the block: *Read the whole file first, then for each 50 paragraphs append ONE line holding that chunk's JSON array to `<dir>/proposal.jsonl` and print `CHUNK <n>`. Print `DONE` after the last.* Then:

```text
Read `<path>`. It's the surviving script of a finished video, one paragraph per line, each prefixed with its index in square brackets; ` ⏎ ` marks a newline inside a paragraph. Your job is the CLAUSE-level digression pass: earlier passes removed stutters, restarts, filler and restated sentences; what's left is clean prose with dead weight inside sentences. THE TEST, per clause: delete it, read what remains, name what the viewer lost; nothing lost is a cut.

Remove: (1) a second example of one idea ("by mentioning in a comment or just chatting with the agent as if you're chatting with a human": one way is the teaching, the simile is padding on padding; find every sibling); (2) a simile or restatement tacked onto a complete clause ("exactly like your company members", "think of it as..."); (3) trailing vagueness ("and stuff", "or whatever", "and so on"); (4) a hedge inside a sentence ("obviously", "pretty much", "basically", "kind of", "I think", "maybe") ONLY where removing it changes nothing ("a little bit better organized" after a comparison carries meaning); (5) a doubled adjective or clause; (6) a self-justifying aside ("for reference", "FYI", "by the way", "don't worry").

Don't cut: anything cueing what's on screen ("here we're in the Delivery space"), a concrete number, product or client name, rationale for a choice, the one commercial or community ask, or a clause whose removal leaves a full stop before a lowercase word.

OUTPUT: a JSON array only, elements `[<paragraph index as string>, "<exact text to remove>"]`. The text must be a VERBATIM substring of that paragraph, character for character, including the comma that belongs to the cut and the trailing space between 2 words; never ` ⏎ ` in a needle (split across the newline); never a needle appearing twice in its paragraph; 15 to 30 entries per 200 paragraphs. A marginal cut is a wrong cut.
```

**Judging what comes back:** resolve every needle against the live document; drop (never guess-repair) one resolving to zero or 2 paragraphs; read each against the don't-cut list (a clause may cue a shot 3 paragraphs later). Strip a leading `, `. A chunk is one `bun run descript edits` batch applied back to front.

### The ratio says whether the list is long enough

Characters removed over characters in the block dump. Below these numbers the list is short, and the take isn't clean.

| | first-take lesson | tight short |
|---|---|---|
| pass 1 | 14-20% | 20-35% |
| pass 1 and 2 | 22-30% | 30-45% |

Pass-2 speaker cuts run far past it (4 Shorts on 20 Aug 2026 kept 25-43% of the raw take). `scripts/needles.example.json` is a finished list. A 72-minute live-demo take is 46% silence (673 s closed by `gaps close --edges`): retakes first, then gaps, then measure.

**Read the finished transcript for what you never listed.** Glued words mean a needle took both boundary spaces (`[a-z][.,][A-Za-z]`); a surviving restart means a short list. Run `candidates.py` on the finished export; a miss is a one-line `fix.json` through the same driver.

## Reorder

`descript move <p> <comp> "<first>" --to "<last>" --before "<phrase>"` lifts one block in one commit. When every block moves, `scripts/arrange.py` takes an **order**: token spans that tile the script exactly once.

```bash
echo '[[0,166],[461,641],[287,320],[166,287],[320,461],[641,5970]]' > order.json
python3 scripts/arrange.py cuts.json order.json --typos t.json --markers m.json \
                          --styles s.json --pins p.json --write
```

A TAU keeps its own `audioSegment`, so non-monotonic offsets are legal; cuts ship as Ignore and a moved span carries its ignored attempts. Refusals: an order that doesn't tile `[0, n)`, a span edge inside a segment, segments that don't rebuild the source text. Durations are computed in **spoken** order before the reorder. Look first for a **second pain recorded after the promise**: hook, pain, pain, the bet, promise, close (40:11 to 29:48 on a CRM build, 24 Aug 2026), then a block delivered after the sign-off. `--styles` paints the cue legend ([descript-cli.md](descript-cli.md)). All payloads are archived: `python3 scripts/dscript.py history` / `restore <id>`. Read the clipboard section of [descript-cli.md](descript-cli.md) before the first run.

## Close the air, last

The rule: every word gap over 0.8 s comes down to 0.8 s, which is `--over 0.81 --keep 0.4` (the CLI needs `over` above twice `keep`). It's the LAST step of the cut pass and runs again after any later `cut`. **`--edges` is required on a finished cut**: a pause that `borders a cut` is skipped otherwise, and those are the longest (one cut: 21.0 s and 14.4 s; plain `close` recovered 5.5 s and reported success, `--over 0.7 --keep 0.3 --edges` took 20 pauses to none, 89.3 s off 25 minutes). Read the `kept` column before believing `saved`; `unmatched word` stays protected; a later `restore` comes back beside a hole.

```bash
bun run descript gaps close <project> <comp> --over 0.81 --keep 0.4 --edges
bun run descript gaps <project> <comp> --over 0.81                         # proof: nothing left
python3 scripts/silences.py calibrate <export.mp4> doc.json "<comp>"   # the room's threshold, not -32 dB
python3 scripts/silences.py deadair <export.mp4> doc.json "<comp>" --keep 0.35   # per-tau cut list
python3 scripts/beatclock.py doc.json --beat "first words" "last words"
```

The gate is 5% of runtime, measured on the rendered file and regardless of the character ratio. Measured 27 Aug 2026: competitors 2.2% (597 s VSL) and 2.6% (533 s); ours 9.9% (`00-intro`, 171 s) and 7.5% (`01-day-1`, 1110 s; 83 s of waiting). Ignore takes pauses with its words, so needles lower the ratio only where they landed; what survives is the pause inside a kept sentence. `calibrate` refuses on duration first, so a stale render is never measured. A beat's clock comes off the document, never an SRT (203.8 s wrong once).

- Never rebuild the tau list from scratch: fresh offset/duration segments with empty text make Descript re-derive the script and drop every flag. Set `isBlocked: true` on the existing taus; to cut inside one, duplicate it with a new id and slice the text.

## Done when

- [ ] `prove_cuts.py` and `seams.py` pass on a FRESH dump, `descript lint` clean, cut ratio measured, pass 2 ran
- [ ] `gaps close ... --edges` ran after the LAST cut and `gaps --over 0.81` reads back empty; deadair under 5%

## The coach's 9 steps

The commands, from finding the plan to opening the page: [coach-steps.md](coach-steps.md).
