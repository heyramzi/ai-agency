---
name: video-script
description: "Picks what to film and writes the words: long-form body, hook, or a Short filed in CutKit. Use on 'what should I make next', 'script this', 'write a hook', 'create a short' or a script that runs long."
tags: [writes, video, youtube]
lane: judgment
---

# Video Script

**A script can be read, understood, followed and presented by someone who knows nothing about the topic.** That holds for every script, a Short filed in CutKit included, and it outranks every other rule in this skill and its references.

The skill has 4 branches on one trunk. What to make next (the 6 pipes, the 4 gates, remix and the share test) is `references/choosing-ideas.md`, and the topic needs a seed before any branch starts. A hook (a Short's 1-3s window, long-form's 30s open) is `references/video-hooks.md`, with the shape bank and hook diagnosis in `references/hook-library.md`. A whole Short, scripted, filed into CutKit and handed over with its on-screen visuals built, is `references/shorts-script.md`. The long-form body is the rest of this file. Nothing ships until it passes the novice test, every fact under it is true, the feed evidence is fresh and the voice pass has run.

## The novice test

Write every line to these 8 rules. Plain words themselves are `humanizer`'s ("Plain words, never thin ideas"); these are what a script adds.

1. **One idea per sentence.** A second "and" usually starts a second idea, so split there. "So" and "because" may tie a reason to its idea.
2. **One new term per sentence, explained in plain words before it's used.** Say what the thing is, then give its name. A term the sentence works without gets dropped, and in a Short it always does.
3. **Literal words first.** At most one comparison per block (per Short), and only when the literal sentence fails to explain. Never a second image for the same idea, never an image the viewer has to decode before the concept.
4. **Each block opens by saying where we are and where we go next**, in plain words: "Your rent is sorted. Now, what your flat loses each year."
5. **The hook (the cold open, a Short's first lines) works with zero prior knowledge.** Later blocks lean on what earlier ones explained, never on more. No form, box number, term or mechanism the viewer has to know already. The stake is said in their words: money they lose, a letter they get.
6. **Native spoken language.** Each sentence is what a native speaker says to a friend, never phrasing translated from another language or lifted from the official text. French: `humanizer`'s `references/french-spoken.md`.
7. **Teleprompter copy.** One sentence per bullet, one number per sentence at most, codes and breakdowns on screen. The reading copy (a block's `spoken`, a Short's clean read) holds only words said aloud: no heading, stage note or screen note. Those go in `onScreen` or the task.
8. **The example is nobody's.** Tell the worked case in "on" and "notre" ("on a un T2 à 180 000 €, on a emprunté 160 000 €"), never "ton prêt" or "ta mensualité": the viewer has no such loan, and a figure that isn't theirs reads as an error (Locameublé 07's opening, and all 5 takes said "on"). "Tu" is for what they do and what they might think. Each figure comes with its inputs the first time it's said ("9 000, c'est 750 fois 12"), and a number's origin is never put off.

**The check, before storing.** Read each block as someone who has never heard of the topic. After it, they can say back what it said, why it matters to them, and where the video goes next. A block that misses one of the 3 gets rewritten, not patched. The cold read (trunk step 5) asks the same 3, plus whose each figure is.

**The failure case.** 7 images in one video (jars, a map, a scale, a coupon, a car...), so the viewer decoded the picture and then the concept. Calqued French ("ta réserve prend une date de fin", "fait tomber la balance juste"). A hook that needed the whole tax mechanism ("-6 152 €, déficit comptable") before anyone knew what the form was. Chained sentences, 3 box codes in one line, terms before their explanation, and no line saying where we were.

## The trunk

**1. Anchor.** Copy before you're good. Pick one competitor video on the subject that beat its own channel (`pnpm corpus outliers` in `~/apple-apps/products/cutkit` for a Short, `references/choosing-ideas.md` pipes 1 to 3 for long-form) and put its transcript beside the draft. Match its moves beat for beat (where it names the tool, where it counts, how long a step runs, where it asks) and swap in his substance and proof, never its words. The Sofiane batch had 40,000 words of rules behind 130-word scripts and no anchor, and came out unreadable.
Before the first draft, open [exemplars.md](references/exemplars.md) and name the entry this draft is closest to.
Done when the brief names the anchor with its breakout and URL.

**2. Feed evidence.** Read `community`'s `references/engagement-what-works.md` before drafting. It scores competitor posts against each account's own median and carries its measurement date. It says what the feed rewards, never what's good; the bans in `@heyramzi/lint` and `humanizer` outrank every number on it.
Over 30 days old, collect the feed again before trusting the page.
Done when the page is under 30 days old or was refreshed.

**3. True before written.** Go as hard as you like on the mechanism, but a number nobody measured, a story that didn't happen or a stake that doesn't exist isn't available on any branch. Read each product claim off its source that session: a price off the vendor's live page, a UI off the component. Invented drama also reads generic, since a model reaching for stakes reaches for the average ones. Proof frame: `references/video-hooks.md`.

**4. 6 story locks** over the finished bullets, one pass each, no beat moving: `references/story-locks.md`. On a body, 3 land hardest: thought narration, embedded truths and contrast words. They buy retention, not reach (the best held in 9 of 13 channels, a coin). Cap the negation pivot ("it's not a project, it's a wish") at one per script, short and concrete; several in 90 seconds is the loudest sign a machine wrote it.

**5. Cold read (mandatory gate).** Give the finished script to a fresh Haiku subagent with no context, told it knows nothing about the topic. For each block it says what the block said, why it matters, where the video goes next and whose each figure is. Then it names the whole thread, the action with its tools and whether it could do it tonight, and quotes the hardest sentence and every image it had to decode. Rewrite what it can't say back before delivering. It reads and never writes. It caught a script CutKit graded B- that the author called unreadable. It tests understanding, not reach (a 66x breakout got 2/5 because it shows its code on screen), so the anchor decides structure. Done when every block passes and a re-read passes.

**6. Voice.** `humanizer` runs over the finished script before anyone reads it on camera, after opening `voice-measured.md`. Count first-person pronouns first: zero on a hook; `references/writing-the-script.md` says where a few are allowed in a body. A dictated take is the script: strip the restarts, change nothing else, and report a gate hit on his sentence instead of rewriting it. Done when `npx -y -p @heyramzi/lint heyramzi-slop <file>` exits 0.

## The long-form body

**Problem, Agitate, Solution, every video, starting from the viewer's pain and the result they want.** Never open on a rule, a tax rate or background: viewers don't care about the mechanics until they care about the outcome. The failure and the stakes amplify the pain, and the mechanism onward is the solution; the board opens in the same order (`whiteboard`, `video-board.md`). The fear has to be already true, the viewer is the hero and you're the mentor, and emotion is spent only in the why, the stakes and the close of the proof. `reviewScript` fails a body that opens on anything else, and any block where first-person pronouns outnumber second-person.

**One thread, no spoilers, few numbers.** Never show the final result before the steps that produce it; one demo at the right moment beats two. Say 3 or 4 numbers a block at most, the rule and the headline one, and let the board hold the breakdown (the save flags more than 8).

**The blocks are named for PAS: Pain, Attention, Solution, then Limit and Ask** (`Douleur`, `Attention`, `Solution`, `Limite`, `Appel` in French), never "Step 1, Step 2". Beat sheet, what each block owes and the argument-video variant: `references/writing-the-script.md`, read before the beat sheet.

**Decide the subject on a number.** The SERP decides if a subject is worth a recording day, alone. 2 lanes open: the unserved query and the stale head. Commands, thresholds and the quarantined keyword report: `references/three-run-control.md`, last section. Never take the runtime off the SERP.

**Runtime, beats and asks are measured.** 158 to 185 beats (about 19 minutes) for a full build; a 10 to 14 minute how-to stays at about 90 to 130 instead of padding with duplicate demos or extra sub-topics. One outbound ask in the last 20 seconds and the viewer's own failure told in full. Check the product's status before writing its ask. Evidence and the 3 ask categories: `references/three-run-control.md`, read when a script runs long or an ask placement is argued.

**Series buy reach once.** Episode one is the reach event, later ones convert the audience it captured. 6 ran 17,874, 11,425, 4,144, 5,209, 960 and 2,258. Front-load accordingly.

**The product's place depends on the channel.** On the guide contains the product: the build is the product and the Ask names it. On a channel where the product isn't the guide's subject, it appears once, as a 3 to 5 beat interstitial read like a sponsor right after the most painful step to do by hand, and nowhere else, "in the app" included. That Ask is the next video, or a lead magnet once one exists, never the product again.

## Storing the script

A video has exactly one script and it lives on its record. Saving it runs the arithmetic half of this page: beats against floor and ceiling, a word cap per beat, a why block first, second person outnumbering first in every block, one action in the ask, no throat-clearing transition, a visible state change ending each block, at most 8 numbers a block, no example figure in the viewer's mouth and no number whose origin is put off. Change one and change the other in the same session. Slop and an off-register take are refused on save.
 A script failing the arithmetic still stores, because 300 words over is easier to trim than to lose. The novice test isn't arithmetic: no save checks it, so it runs before the save.

A build video carries its prompts. A block's `prompts` is a list of `{ step, prompt }` pairs in the order pasted into Claude, each adding one thing to what the last built.

A take too long for one sitting is recorded in parts. Set `part` (1, 2, 3) on each block, and each part ships as its own upload.

The description is stored with the script, before the take. Write the composer's plan (asks, contents line, chapters from `startsAt`, `durationSeconds`, plus `part` and `title` for a split video) and store `{"description": [...]}` through `concepts set <id> --metadata-file`. The rules are in `youtube`'s `references/description-block.md`, and `heyramzi-slop` runs over it.

`overlays` names only this script's CTA clips: one for the outbound ask, plus subscribe, like or comment only where a block makes that ask on camera. Check each name against the CTA shelf at `/design` before storing, because a name not on it is dropped silently.

The other 4 surfaces (ClickUp task, board fields, Descript project, calendar row) are in `references/five-surfaces.md`, read once the video goes into production.

Done when the save returns no `problems` and the overlay names exist on the shelf.

## Before it ships

- Every block passed the novice check and the cold read said each one back.
- Beats inside the runtime's range, with the runtime stated at the top and no bullet past 25 words unless quoted.
- `python3 .claude/skills/video-script/scripts/story_metrics.py <script.json|take.txt> --duration <s> --grade` shows zero fails; every warn fixed or answered in a line. Thresholds and what `teardown.py` prints: `references/story-locks.md`.
- The 4 draft audits ran (2 usable things early, eyes-closed pass, tolerance reset and one debatable question) and the 6 locks too.
- Every number traced to something measured, and no arithmetic on camera.
- A Short goes through CutKit's `check_script`, and `pnpm jev score opening` is a hint only: the opening model failed its held-out test, and a craft grade didn't track breakout on 20 competitor Shorts (rank correlation -0.06).

Done when `humanizer` ran over the whole thing and `concepts script` stored it.
