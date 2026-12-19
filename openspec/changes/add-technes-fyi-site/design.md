## Context

The sibling sites are all served the same way: `docs/` on `main` of the specification's repository, deployed from the branch, with a `CNAME`. `episodes/docs` is the newest, and its archived change `add-episodes-fyi-site` is the model for this one.

This repository has no `docs/` directory, and Pages is off. The technes.fyi zone is on Cloudflare and has no apex `A` record. technes-cli 0.4.0 has a Homebrew cask.

Three things differ from episodes:

- `technes decide` needs a terminal and has no option that answers for the person, so the example can't be built entirely by a script.
- A skill is stale only when a claim can be looked up and has been withdrawn, so the example needs a claims workspace as well.
- technes has no option to fix the clock, so the example's times are those at which it was built.

## Goals / Non-Goals

**Goals:**

- A page read in five minutes that leaves a practitioner knowing why a skill needs its reasons, who makes it standing practice, and what happens when a reason is withdrawn.
- Everything on the page true of the README.
- A site recognisably from the same hand as its siblings, deployed by the same steps.

**Non-Goals:**

- Rendering the specification as web pages.
- A blog, subdomains, analytics or a GitHub Actions workflow.
- Publishing results from `technes-trial`.
- Editing the sibling sites.

## Decisions

**The site is in this repository, not in technes-cli.** It introduces the profile, and every sibling keeps its site beside its specification. A repository of its own, like `particulars-website`, would suit a blog, which this isn't.

**The headline is "A habit outlives its reason."** The README says a skill whose belief was withdrawn "carries on, the way a habit outlives its reason". That is the problem the profile exists for, stated as a claim. Rejected: "Know-how that keeps its reasons", which is accurate but reads as a tagline. A muted line under the hero diagram credits *Forgetting* §8 and §9 and Bainbridge's "Ironies of automation", all of which the README cites.

**One story runs through the page.** It is the README's own: a search tool returns only its first hundred results, a harness writes a skill that works around this, and then the tool gains a cursor. The hero, the two fates and the example all use it, so the reader learns one case.

**The sections, in order.**

1. Hero: the eyebrow "technes · an open profile for procedural memory", the headline, a lead, two calls to action, a diagram of a skill with its reason gone, and the credit.
2. "One skill, two fates": the same skill kept without its reasons, where it carries on and nobody notices, and with them, where the person is told. Three cards follow, one for each thing the README's Problem section says goes wrong.
3. "Who decided?": a harness may draft a skill and try it; making it standing practice is the person's act, or one under a policy they set. What was approved is what runs, because a version never changes.
4. "It reports. It never repairs.": a withdrawn reason is brought to the person and nothing else happens. The family diagram is here.
5. "Read by a second reader": the validator, the counts and the generated figure.
6. "Start in your terminal": install, then `init`, `draft`, `trial`, `decide`, `stale` and `validate`, with links to the specification, the CLI and its release.
7. Footer: the licences.

**The family diagram has no arrow into technes.** A skill cites the claims it rests on and the episodes it was drawn from, and a claim cites episodes and the intention it bears on. No format's record names the skill that was used. Nothing is drawn between technes and intentions: an act may name a policy kept there, but that is optional and would look like a dependency.

**The example is invented, and says so.** `docs/example/knowledge` is a particulars workspace with two claims, and `docs/example/practice` is a technes workspace with one skill, `search-web`, that rests on both. Ada makes it standing, and then the claim about the hundred results is retracted. The second claim still holds, so the figure shows that a report names only the reason that went. Nothing in either workspace is edited by hand.

**A person types the decision.** The build commands are in `docs/README.md`, and stop at `technes decide` for someone to run it at a terminal and type the answer. Faking a terminal would put an act nobody made into the example for a profile whose point is that a person makes it. The person in the example, Ada, is invented, and `docs/README.md` says that whoever built the example typed her answer.

**The figure is generated from the committed example.** `docs/reasons-figure.py` runs `technes show search-web --history --json` and `technes stale --json` with `--claims` set to the example's claims, and rewrites the SVG between `REASONS-FIGURE` markers. It draws the skill, its two reasons with the withdrawn one marked, what it was drawn from, and the acts with whose each was. It leaves out ids, and anything that depends on when or where it is run, so a second run gives the same bytes. The caption names the CLI version.

**The page states both feedback counts.** Building the validator raised 41 questions, and all are settled. Building the rest of the tool raised five more, and all are open. Saying only the first would overstate how finished the text is. Both are counted from `SPEC-FEEDBACK.md` before each publication.

**`docs/.nojekyll` is added, which the siblings don't have.** A branch deployment runs Jekyll, which turns a Markdown file with front matter into a page. The example contains a `SKILL.md`, which has front matter, and it should be served as it was written.

**The accent is plum:** `#8a3a78` on light and `#e29ad0` on dark. Teal, indigo and amber are taken, and red already means stale. The neutrals, type scale and SVG classes are copied from episodes.fyi. Contrast is checked in both schemes.

**DNS is the four GitHub Pages `A` records, DNS-only,** so that GitHub can issue the certificate.

## Risks / Trade-offs

- [The page and the README disagree] → Outside the terminal section and the figure the page names no field or CLI verb, and each sentence is read against the README before publication.
- [The counts go out of date] → Accepted, as for the siblings. They are tallied before each publication.
- [The example can't be rebuilt byte for byte] → Ids and times will differ. The committed example is the one the figure is drawn from, and regenerating the figure doesn't rebuild it.
- [`technes` finds the wrong claims workspace] → The script always passes `--workspace` and `--claims`.
- [A reader takes the example for a real practice] → The caption says it is invented, and its people are at `example.com`.
- [The plum accent is too close to the stale red] → Checked in both schemes. Stale items are also marked in words, never by colour alone.

## Migration Plan

1. Merge `docs/` and the README edits to `main`.
2. Turn on Pages from `main`, `/docs`, with technes.fyi as the custom domain.
3. Add the DNS records, wait for the certificate, then enforce HTTPS.

To roll back, turn Pages off and remove the DNS records.

## Open Questions

- Whether `www.technes.fyi` should redirect to the apex. It needs only a `CNAME` record.
