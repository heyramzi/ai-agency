# Shorts script

One reference for the whole job: the structure, the corpus of hooks that ran, and the note shape.
A Short written with none of them loaded comes out as an essay paragraph. So
the pieces specific to a whole Short live here, and this is the one to load when somebody says
"create a short". The novice test, the truth rule and the voice pass are the trunk's, in
`SKILL.md`, and outrank everything here.

## The job

A script he can shoot straight off his phone and that sounds like him talking, not reading. That
means **the ends are written out and the middle is bullets.** He says the first and last lines word
for word and the middle his own way, so a fully scripted middle comes out read aloud and flat. Say
each written line out loud before filing it. If you run out of breath or it sounds like a slide,
rewrite it.

## What makes a Short work

Read this before the first line. It's what the numbers say, and it outranks every checker below.

**The hook makes the viewer feel something, always.** Fear or anger, sadness, or happiness, or a mix of them. Name the emotion before writing, then pick the template from [hook-library.md](hook-library.md) that carries it. A hook that states a fact or a date with no feeling fails however well it's shaped (The author, 30 Nov 2026, after 6 Locameublé Shorts that "create zero emotion"). What he rewrote LMS01's hook to: « Si tu loues un meublé, tu risques de passer à côté d'un impôt qui peut te coûter très cher. »

- **Say the risk flat.** "Tu risques de", never "peut-être" or "les impôts t'ont peut-être laissé...". A hypothesis is the writer covering himself, and it kills the fear.
- **Build on a real case, quoted.** A forum post, a Reddit thread, a taxpayer's complaint and the tax office's answer (plus.transformation.gouv.fr publishes both). Its own words carry the anger. Never invent one: with no real case, the Short runs on the viewer's own numbers.
- **Business words, not the tax office's.** "Un investisseur", "une facture", "un courrier", "5 % en plus". Never "un contribuable", "un avis", "une relance", "une majoration": "On n'est pas inspecteur des impôts, on n'est pas politique."
- **No costume.** "T'as", "Eh bien non", slang and "tu" thrown in to sound young read as an adult imitating teenagers. Say it the way you'd tell a friend who also invests. When the tone is doing the work, the idea is empty: find a better idea, not a punchier sentence.

- **The wording of the first line barely matters. The idea in it does.** On 8,205 transcribed Shorts in CutKit's corpus, first-line length, a question, a number or "you" each move the winner rate by a factor of 0.93 to 1.13 (base 35%). Thibault Diringer's French landlord Shorts at 30k to 150k views open on 25-word sentences. A short, well-shaped hook on a dull idea still flops.
- **Open on a loss on the viewer's own money, with its size.** "Plus de 95 % des taxes foncières sont erronées", "jusqu'à 43 % d'impôts sur vos loyers", "pas un, pas deux, mais trois impôts". Deadline-and-hassle openers ("ton avis se paie avant le 15, tu le trouves pas") carry no loss. Good news ("pas perdu") carries none until a wrong belief puts money at risk.
- **Show a common mistake being made, and someone stopping it.** Within one creator, the tax winners are a person about to lose money on a belief the viewer holds: the raise that "pushes you into a higher bracket", the refund that's "a good thing", the whole loan payment put down as a charge. The flops from the same creators explain a topic ("this video is about how taxes work", "a 401k is a retirement account...").
- **One idea, one worked example in round numbers, computed out loud.** "1 000 € à 1,2, ça fait 1 200." Never cents (6 655,60 €), never 3 points plus exceptions.
- **No term that needs a definition.** "Exonéré, ça veut dire...", "La liasse, c'est le formulaire..." stop the Short dead, so say the thing in plain words and leave the term out ("le formulaire de ta location", "tu deviens propriétaire, donc ça se déduit pas").
- **An enemy helps.** The tax office's mistake, a bug, a paid offer for something free. The creator is on the viewer's side.
- **News and reform travel furthest** (Dougs on reform, 21k to 31k on a small sample). E-invoicing Shorts stay under 9k even at Dougs, so that topic gets the money angle (don't pay for it) or doesn't get made.


## The order of work

1. **Mine the raw transcript for an action, never the wiki note for an insight.** The nugget is
   something a viewer can do tonight with tools named out loud: a site, a command or a line to paste.
   "Install shadcn, then add one line to CLAUDE.md", never "a component library plus a rule". A
   summary note has already turned his words into categories, so the names are gone before the
   script starts. Try 3 tests: could a stranger do it from the Short alone, repeat it to a friend
   in one sentence, and want to send it to someone (`choosing-ideas.md`, the share test)?
   Weigh the topic before the first line too, with `scripts/topic-demand.mjs`:
   a weak topic gets archived, never rewritten.
   Keep the analogy he reached for live, because that's usually the angle nobody else has. Then the truth rule, which is the trunk's and outranks everything here: every
   name, command and "I did" is checked today, or the re-check block says what to do before shooting.
1b. **Start from an outlier, never a blank page** (`SKILL.md`, the trunk). `pnpm corpus outliers
   --watchlist` in `~/apple-apps/products/cutkit` lists Shorts at 5x or more of their own channel's median,
   from the last 90 days, on 10k to 250k accounts, where the idea carried the video and not the
   name. Take the one closest to the subject and write beside it, beat for beat. Nothing close
   (try `--all`, or `--days 365`): `node scripts/top-band.mjs <niche words> --n 8` ranks every size. Copy its moves, never its words: they name the tool in its own sentence, count out
   loud and show each step working.
2. **Pick an opening shape by number** from [hook-library.md](hook-library.md),
   the 30 shapes reverse-engineered from 475 banded openings plus our own posts. Then write 3
   variants on different mechanisms and rate each one for drop-off, per [video-hooks.md](video-hooks.md).
   Write the 2nd beat too: the doubt the viewer already has, said out loud. Then run the 7 moves
   in the library's Part 0, the fixes he makes on camera when a written hook doesn't hold.
3. **Build the body on the anchor's structure**, using [shorts-structures.md](shorts-structures.md):
   outcome hook, named method (only a name you'd say anyway, like "money first": "I call my fix
   the one library rule" is a label made up for a checker), 2 or 3 steps each carrying an example, a flip at about 25 seconds
   that still leaves a fact standing when you delete it, then a reply-trigger CTA whose artefact
   exists before the post goes out. When the beats depend on each other, use its optional
   promise-and-payoff variant and review every opened question against its answer in the brief.
4. **Shape the note** per the note shape in [shorts-structures.md](shorts-structures.md): title
   `CODE · name`, `CLEAN READ` on top, then `---`, the metadata row, `INTRO` / `MEAT` / `OUTRO`
   with timings, the text hook, the first frame, `RE-CHECK BEFORE SHOOTING`, the TikTok cut,
   description, first comment and hashtags. Read the newest note in the live batch first, because
   its re-check block is where corrections pile up.
5. **Run the gate.** `npx -y -p @heyramzi/lint heyramzi-slop <file> --register=shorts` on the clean read, then the
   `humanizer` read by eye. Fix a rate by rewriting the sentence, never by gluing 2 together with
   "and". 2 hits stay when you'd defend them out loud, because the top band runs on both: a
   "here's how" opener and a 2-beat slogan ("one library, one rule"). A hedged or comforting hook,
   the tax office's words and stacked slang fail it. The hook shape, its length, counted steps and
   the reply ask only print under `review`: they flagged the author's own best hook. CutKit's `check_script` is a lint, not a gate: read its
   failing items once and fix the real ones, never rewrite in a loop to raise the score. Its letter
   ranks the score against competitor scripts, so a weak pool turns a weak hook into a B+ (the old
   "Short CFE 6" draft got 72 = B+ with a 21-word setup opener, TSK-3958). It doesn't track breakout (rank correlation -0.06 on 20 competitor Shorts) and gave S12 a B- when the author called it unreadable. The test is "What makes a Short work"
   above, then the novice check in `SKILL.md`. A batch fanned out to subagents goes to `video-producer`, never general-purpose.
6. **Take the code** off `social`'s `scripts/ledger.json` plus the closed Socials tasks,
   never off memory. Then file it in CutKit, never Apple Notes. The script library is CutKit,
   so it's on his phone's teleprompter:
   `node ~/apple-apps/products/cutkit/ios/cli/cutkit-scripts.mjs push <clean-read-file> --title "CODE · name" --label "<pillar>"`
   The body is the clean read only, because the phone reads the whole body out loud. Everything
   below the `---` in the note shape (metadata row, re-check block, TikTok cut, description, first
   comment, hashtags) goes in the Socials task description instead. The pillar label comes from
   the code's letter: `S` Skills, `C` ClickUp, `A` AI and agents, `L` Lifestyle, `P` Product, `M`
   Mindset. A push with a title that exists updates that script, never adds a copy. Open a `to do`
   task on the Socials list whose description says `Script: CutKit > CODE`.
6b. **Build what's on screen before the take.** Whoever writes the Short
   also makes the visuals, the dashboards and screens he shows as b-roll, overlays or a screen share.
   A re-check line that says "have a dashboard on screen" hands him the build. So give every line that
   shows something one of 3 sources. A real screen is a product he owns or a demo workspace, never a
   redraw and never a client's data, with its UI in the language the Short is spoken in. A drawn
   clip is an idea with no screen, like a keep or drop list. The third is his face. Write that shot list into the Socials task under `ON SCREEN`, each row
   with its line, its source URL and what it adds. Then spawn one `motion-designer` with the list:
   it captures the real plates and renders the overlays at 1080x1920. A screen he records himself gets
   its page set up, signed in and on demo data, with the URL in the task.
7. **The reasoning goes in the batch brief**:
   variants, ratings and surfaces. The spoken text never goes there. It lives in the CutKit script.

After the take, the coding, the edit and the scheduling are `social`'s `references/shorts-production.md`.

## The 2 references

| File | Read it when |
| --- | --- |
| [hook-library.md](hook-library.md) | Picking the opening, the 2nd beat, the flip or the text hook, or diagnosing a hook that fails |
| [shorts-structures.md](shorts-structures.md) | Building the body, the skeleton's template, the note shape, platform specs and the algorithm |

## Checklist

- [ ] The opening states a loss or a mistake on the viewer's own money, with its size, and the body is one idea with one round-number example and no definitions
- [ ] The opening names a shape from the hook library, and 3 rated variants sit in the brief
- [ ] The 3 surfaces (frame, burned text and spoken line) make one claim
- [ ] The clean read works out loud, the middle is bullets, and the ends are written word for word
- [ ] The anchor Short is named in the brief, with its breakout and URL
- [ ] The cold read, knowing nothing of the topic, said back what it said, why it matters and the action with its tools, and its hardest sentence got rewritten
- [ ] The gate ran on `--register=shorts`, and every hit left in is one you'd defend out loud
- [ ] The CTA's artefact exists, or the re-check block says it gets made before publishing
- [ ] Every line that shows something has its real screen, drawn clip or face in the task's `ON SCREEN` list, and the overlays are rendered or briefed to `motion-designer`
- [ ] The clean read is in CutKit under its pillar label, the rest is on the Socials task, and the task says `Script: CutKit > CODE`
