# The checks: doctrine, strategy, the writing score, the export gate

## Contents

[Doctrine checks](#doctrine-checks), [Strategy checks](#strategy-checks),
[The writing score, out of 10](#the-writing-score-out-of-10), [The local cut checks](#the-local-cut-checks),
[The Tella route checks](#the-tella-route-checks), [The export gate](#the-export-gate)

A check returns `pass`, `fail` or `n/a`, and a `fail` names its source file. A check that can't name its source is an opinion and stays out of the report. A published video is never the proof a flag is fine: past edits carry their own faults, so read them for shape only (chapters, card pace, where motion sits), and fix the flag or prove the check wrong. Open this when coaching a take (the first 3 sections), after any local cut, and before any export (the last).

## Doctrine checks

Did the take obey the rules the script was written under? Source: `video-script` and a 3-run control read off one channel that shipped the same argument 3 ways.

- D1. One outbound ask, in the last 20 seconds. Outbound means buy, book, download, link, join (subscribe, like, comment don't count and may come early). Fail on more than one, on one before the final 2% of runtime, or on a close offering 2 actions (2 convert neither). The losing control run asked at 11% and lost 3 to 5x. It runs before the word count.
- D2. The failure told in full. The founder's own: the specific agency, the number and the night. Fail if it's one line, or only somebody else's, or the viewer can't see themselves in it (a credential or good week is the ego cut D9 removes). `n/a` with no failure block, worth a line under "Also seen".
- D3. No arithmetic on camera. Show the number and its artefact, never derive it (90 s of it only in the losing run). Fail on any figure computed aloud from others.
- D4. Every build block ends on a visible state change. Compare each delivered block against its planned `endsOn`; fail on a block ending on a summary with nothing changed on screen.
- D5. Camera language outside, mechanics inside. Fail if a mechanic is named in the cold open, stakes or ask.
- D6. Every number has an artefact. Fail on a figure spoken with no proof named or shown; one invented figure costs the position.
- D7. Runtime and word budget. 3,600 to 4,200 words at 190 to 200 wpm is about 19 minutes (beat 29 in the control). Fail over 4,500 *delivered* words, after retakes are discounted; report raw and discounted separately, judge the discounted.
- D8. The hook is the planned hook. The first 30 seconds are `video-script`'s hook branch, wording load-bearing. Fail if the quoted cold-open lines were paraphrased; `n/a` if a different hook was kept (say which shipped).
- D9. First person at zero. Count I, I'm, I'll, I've, my, mine, me, we, our against you, your, yourself. 4 Shorts (20 Aug 2026) measured 12 against 63, and 2 had a literal zero. `take-stats.py` returns `firstPerson`, `secondPerson`, `firstPersonHits` (each with the sentence to rewrite) and `firstPersonInOpen`. Fail on first person outside 4 jobs (a hedge on his own number, the DM ask, an assignment, a line somebody else said, plus D2's failure block), and on any in the open (first 30 s long-form, first sentence of a Short). Quote the worst and write the "you" sentence. Source: `humanizer` ("On camera, every I is a you").
- D10. The story gate (computed, not read): `python3 .claude/skills/video-script/scripts/story_metrics.py transcript.txt --duration <seconds> --grade` returns 7 rules, each with the breaking sentence and its percentile over 627 videos. Fail on every FAIL row (banned throat-clearing, a re-hook with no fact across the seam, over 3 negation pivots, hedging above corpus p90, 831 s with no question reopened, contrast below p10). WARN goes under "Also seen". `n/a` when the transcript has no punctuation (yt-dlp captions; Descript exports are punctuated). Quote the printed sentence, never the count alone. None of these axes separated a winner from a control, so a fail is a retention finding, never a reach one: say so in the report.

`take-stats.py`'s word lists and all of `story_metrics.py`'s pattern lists are English-only: on a French take they read false-zero passes.

## Strategy checks

Source: the competitor dossiers, the findings that replicated across channels.

- S1. The title names a specific product, never a category word ("AI", "systems", "automation"). 6 channels agree. `jordan-ross.html` (1.93x vs 1.22x), `liam-ottley.html` (1.61x vs 0.90x, n=264), `chase-ai.html` (0.61x penalty for naming none).
- S2. The artefact is the subject of the frame: a face beside the tool is fine, but a face in place of it fails. Fail if the concept's thumbnail has no artefact. `ross-harkness.html` (24 videos, zero overlap between face and no-face bands), corrected by `liam-ottley.html`.
- S3. It teaches a build (the largest effect; separates a 7.7x asset from a long video). Fail if it explains running an agency and doesn't build the thing on screen. `liam-ottley.html` (938 views/day instructional vs 82, 53, 241), `michele-torti.html` (tool courses 1,487 vs agency-business 83).
- S4. No money-claim framing: 0.90x on Ottley, 1.29x on Abdaal who sells an aspirational life to a general audience; ours isn't that category. Fail if title or thumbnail leads on revenue.
- S5. A promise the viewer can picture reaching next quarter: $20,000 beat $100,000 by about 2x age-adjusted (Matt Gray: 11x on an age framing). Fail if it addresses the arrived. Source: the 3-run control dossier, one more channel.
- S6. Length isn't the variable. Never recommend "longer" or "shorter" alone (Ottley's 60-minute cliff is the annual flagship; 10 to 60 minutes sits within 15% of his median). Never fails a video; it stops the report inventing a length note.

**Deliberately not checked:** hook craft (5 channels, a 232x range on identical openings: hooks govern whether people stay, never how many arrive, so "your hook was weak" has no evidence), cadence (a floor), Shorts.

## The writing score, out of 10

One number on the front of the report so the ledger shows a line moving. **It scores the writing, never the delivery** (restarts, truncations, filler, pace are excluded: the edit removes them, so counting them punishes one fault twice). 10 lines at **1, 0.5 or 0** each, each naming its evidence (the sentence that earned or lost it; W7 to W9 the measurement or the absence). A line you can't evidence is unscored, and the total prints over the scored count. Print `x.x / 10` unrounded with the 10 lines (3.0 and 3.5 are different recordings).

| # | Line | 1 | 0.5 | 0 |
| --- | --- | --- | --- | --- |
| W1 | Own failure in full (D2) | specific agency, number, night, viewer living it | one line | absent or someone else's |
| W1b | First person at zero (D9) | zero, or survivors do the 4 jobs | one stray | opener, credential or process about the speaker |
| W2 | One outbound ask, last 20 s (D1) | one, in window, one action | drifted early | 2 asks or 2 actions |
| W3 | Every number has an artefact (D6) | all | one floats | only vague quantifiers |
| W4 | No arithmetic (D3) | none | one aside | sustained calculation |
| W5 | Blocks end on a state change (D4) | every one | over half | end on sentences |
| W6 | Camera outside, mechanics inside (D5) | clean | one leak | mechanics in stakes or ask |
| W7 | Word budget (D7) | 3,600-4,200 delivered | within 15% | outside |
| W8 | The proof block exists | artefact doing the thing, 2 configurations from one input | a screenshot | nothing |
| W9 | The honest limit exists | who this doesn't fit, said plainly | hedged | nothing |
| W10 | The story gate (D10) | zero FAIL | one FAIL or 3+ WARN | 2+ FAIL |

W1 to W7 read straight off the doctrine verdicts so the score can't disagree with the table. W1b shares W1's point (half failure, half count). W8 and W9 are structural and the 2 most often missing: a tour scoring 3 can reach 5 without changing a word it has, say so. W10 is computed (it was a judged "register" line 2 reviewers scored 2 ways); the denominator stays 10 so `writingScore` stays comparable, and `humanizer` audits register separately.

## The local cut checks

- `editor-os verify <name>` transcribes what the render plays and flags a repeated line, a long pause
  or a Short over length. Run it before you say a cut is clean. It's the only check word times can't fool.
- `editor-os cutcheck <name>` waits for the preview (`cut.review.mp4`) and the check the studio runs
  on it after every render: speech with no words, a pop and a cut inside a word. Length and loudness
  are checked on the final only (`editor-os final <name> [--wait]`, to `cut.mp4`). It also
  fails on what the shelf shows from edit.json alone (a layout and its overlay apart, a scene held past
  6s, a hook title on a layout that draws none or a Title scene under 1s), so a PASS means the shelf
  is clean. It blocks while the preview renders, up to 15 minutes, so don't poll it. A run saves
  `.check/frames.png`, a frame at 0.5s and at each scene and overlay: open it every time. Each
  failing cut also gets a filmstrip PNG for a visual jump or a hidden caption, which no number
  catches. Fix, save once, and check again. After 3 tries that still fail, stop and tell the person
  which cuts and why, in plain words. They only polish, so they never see a preview that failed.
- Every final that lands is also kept as `versions/v<N>.mp4`, so a new final never loses an earlier
  cut. Label it when you ask: `editor-os final <name> --summary "<what changed>" --change "<one>"`;
  with no label it says what moved since the last version. `editor-os versions <name>` lists them
  newest first, and `--restore <n>` puts vN back as `cut.mp4` without rewinding the edit, so the
  next final renders the edit as it is now.

## The Tella route checks

`place` printing what it sent is the claim, not the proof. Tella renders nothing on disk, so read
the video back through Tella's MCP (same key, `https://api.tella.com/mcp`):

- **Every section change**: a frame just before, at and just after each section's start
  in one `get_filmstrip` per clip (`clipId`, `timesMs` on the clip's playback clock, `subtitles: true`),
  or `editor-os tella frame <project> --at <mm:ss>` for a single still. Each shows its card's favorite,
  with no blank, stretched or base-layout flash.
  The strip is a base64 JPEG in the MCP result's `content` (the item with `type: "image"`), not in
  `structuredContent`, which only lists the tiles; `mcpClient` returns `structuredContent`, so a script
  reading the image through it gets `undefined` (`img.data`). Call the MCP raw for a strip.
- **Every cut join, by eye**: `editor-os tella frame <project> --seams` saves Tella's render (cuts and
  layouts drawn) 100 ms either side of each join to `.check/tella-frames/`. Open them: a jump in the
  screen or a layout flash at a join shows there. It skips joins from cuts under 2 s (`--min-cut`), since a
  trimmed take has one per silence trim: on the 47 min LMNP take it passed 100 frames without finishing (TSK-4055).
- **The open**: `get_filmstrip` with `intervalMs: 250` over the first 3 s. The hook reads with the sound off.
- **Every overlay**: a frame mid-overlay, with its alpha drawn and the face clear.
- **The seams**: `get_clip_preview` returns an MP4 URL with the clip's audio. Cut each seam's few
  seconds to audio (`ffmpeg -ss <s> -t 6 -i preview.mp4 -vn seam.mp3`) and listen once. A clipped word
  moves the drop by a whole word in edit.json, then `place` again.

The report says which of the four ran. A seam you didn't listen to is named as unheard.

Two checks run without being asked, from `cutcheck <dir>` and before every Tella export:

- **System audio.** Each clip that plays a mic and has `systemAudioVolume` above 0 gets its
  Microphone and System Audio tracks read off `list_sources` and correlated. A match within 5 ms at
  0.5 or more is the mic again (Wave Link 3's loopback, missing from Tella's list), so the clip fails, named,
  and the export sends nothing. Fix: `systemAudioVolume` 0. A clip whose computer sound is wanted
  gets "computer sound" in its name. Unreadable tracks fail on the setting alone.
- **Second voice.** `cut doubled <file|dir> [--limit -10]` reads any export, a Tella `cut.mp4` or a
  local render, for a copy of the voice 0.45 to 3 ms behind it, and fails above the limit.
  `cutcheck` runs it on the render, and on Tella's `cut.mp4` once downloaded. Under -20 dB it
  fails clean takes: on the take that set the limit, the raw mic alone reads -13.3 dB at 0.49 ms,
  its clean re-export -14.3, the doubled export -1.9. A copy that Studio Sound has resynthesised
  reads like a clean take (-16.3 on that take's shipped export), so the system audio check is the
  gate and this one is the backstop.

## The zero-feedback gate

The goal of a Tella handoff is that the author watches it and has no note (The author, 9 Dec 2026: "objectif feedback zéro"). Every note he gave on "Déclarer son LMNP" (TSK-4115) is a check here, run before handoff, each with its proof. A note he gives that this list didn't catch becomes a new row the same day, and a code check where the API can see it.

| Check | Proof |
| --- | --- |
| Every retake cut to its last full take, digressions and asides out | `candidates.py --check` and a full read of the kept words from Tella's live transcript |
| Every section is a brand saved layout, none Custom | the layout track read back |
| Camera layouts fill the canvas: no border, at every Cam level | a frame per level |
| Only Cam X1 and Cam X2, alternating; Bubble v2 is the default, the camera only for a concept said to camera | the layout track read back |
| No two neighbouring sections with the same layout | the layout track read back |
| The author's hand-made section choices kept | `place` reports the sections it left alone |
| Chapter cards number from 1 on the first card shown | a frame at the first card |
| A site, tool or price he names is shown as a real screenshot on his words; competitors blurred, the official site named | a frame per screenshot |
| A screenshot replaces the text card under it | the overlay list read back |
| Text cards only over full-screen camera (Cam X1, Cam X2): a screen stretch stays Bubble v2, never pulled to the camera to hold one | `plan` and `place` name no refused `Text Left + Right` row; `place --text-only` says Tella has every card and none of a refused row |
| One overlay at a time, inside the canvas, off his face | frames at each entry, exit and hand-off |
| The brand's name card on "je m'appelle the author"; one card only | frames at entry, middle, exit |
| The brand's shared app animation and CTA, from the Library, on the product mention | a frame per beat |
| Text cards in the brand font | a card frame |
| Music bed at the brand level (Locameublé 0.053) | the bed's volume read back |
| Mic recorded without Wave Link's Noise Removal (S onsets intact) | 5 ms jumps per minute on a raw minute, before the first cut |

## The export gate

Before export, on every video:

```bash
bun run descript settings <project> [composition]    # settings 1-13 below, then the faults; exits red while one is left
bun run descript settings after.json                 # or a document saved by `doc --out`
```

**Audio** (Select All scenes, every time; per scene you fix it 4 times and miss the 5th): (1) Studio Sound on, 50% (60-70% only if muffled, above sounds like a phone call); (2) Lower other audio on, volume 10%; (3) word gaps over 0.7 s down to 0.3 s; (4) one live track, the microphone, every other muted AND out of the script (a muted track still in the script comes back at export).

**Face** (same numbers on CAM and CAM GS, on every card: Descript shows one layer's panel at a time, so the card before can carry a default nobody touched; the CRM cut had default Uplighting on four): (5) Uplighting strength 10%, foreground 50%, background 0%; (6) skin smoothing 10%; (7) blur speaker background one value everywhere; (8) color adjustments None (a grade belongs to the shoot); (9) green screen on for CAM GS, off for CAM.

**Green screen stack:** (10) CAM GS on top, text or shape under, CAM at the back (index 0 is nearest the viewer); (11) CAM GS in CAM's box: `bun run descript layer copy <p> <comp> <card> <layer> --to all`, never eyeballed; (12) no leftover duplicate cameras (a restamp switches the old one off and leaves it: 3 restamps leave 3 hidden cameras). The twin must sit on CAM's clock to half a frame: `tracks` gates it, `track shift <project> "CAM GS" --to CAM` repairs it ([projects-and-media.md](projects-and-media.md)).

**Frame and finish:** (13) frame 1920x1080 or larger (and read `videoMetadata` before any export: a 1280x720 canvas threw away a 4K take); (14) smart transition in and out wherever the shot changes; (15) names spelled right (ClickUp); (16) watch the whole video once with sound. **Update the captions before EVERY export and before each platform render** (a cut moves every word; the caption layer keeps old text and timings; YouTube and TikTok are separate exports). A cut's length comes off `layout cards` or the last timecode, never the music bed's seconds (the bed is 181 s under a 2:21 cut).

| Setting | The value | In the document |
| --- | --- | --- |
| Studio Sound | on, **50%** | `mediaRefs[].audio.speechEnhanceEnabled` + `studioSoundIntensity` |
| Lower other audio | on, **10%** | `compositions[].duckingParameters.gainReductionAmount` |
| Shorten word gaps | applied, over 0.7 to 0.3 | `compositions[].features.shorten_word_gaps` |
| Uplighting | **10% / 50% / 0%** | `com.descript.uplighting`, first 3 numbers |
| Skin smoothing | **10%** | `com.descript.skinSmoothing[0]` |
| Blur speaker background | one reading on every card | `com.descript.backgroundBlur[0]` |
| Color adjustments | None | `com.descript.colorAdjustments`, 9 zeros |
| Green screen | on for `CAM GS`, off for `CAM` | `com.descript.backgroundRemoval` |
| Layer order | twin, graphic, camera | `cards[].layers[]`, 0 nearest |
| Frame | 1920x1080 or larger | `compositions[].videoMetadata` |

Studio sound sits near 50%, other audio stays low, and the green screen and the regular screen share the same uplighting and skin-smoothing settings (10 / 50 / 0 background brightness).
A percentage is a number and never a taste: one b-roll clip at 70% is a fault, and cards differing on one look row read as "the face flickers", so the gate compares twins card by card. Shadow, Border and corner radius belong to the layout and are held to nothing.

The command can't see the key itself (a clean edge on a busy frame is a look), the captions, chapters and end card; the cut's checks are in [cutting.md](cutting.md). Repairs:

```bash
bun run descript studio <p> <track|media> --on --intensity 0.5      # Studio Sound
bun run descript gaps close <p> <comp> --over 0.7 --keep 0.3 --edges
bun run descript layer effect <p> <comp> <card> <layer> uplighting --value "[0.1,0.5,0,0.05,-0.05,0]"
bun run descript layer copy <p> <comp> <card> <layer> --to all      # one look onto every card; --to a,b,c or `selected` + --layout/--from/--until also one commit
bun run descript layer set <p> <comp> <card|all> <layer> --to 0     # stack position, 0 is top, -1 the bottom
bun run descript layer sweep <p> <comp>                             # hidden duplicate cameras
bun run descript resize <p> <comp> 1920x1080
bun run descript track mute <p> <track>                             # leave one live track
```

Lower other audio has no verb: set it once per composition on All scenes in the app.

- The SRT is the timecode to trust. The markdown transcript with `timecodes.on_paragraphs` drifts late (0 s at the open, 58 s by 5:30 on a 24:57 cut); `layout cards` agrees with the SRT.
