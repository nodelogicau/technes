## Why

`technes/0.1` is declared and technes-cli is released, but the only way in is a long specification. Nothing lets a practitioner learn in five minutes why a skill needs a way back to its reasons. The three siblings each have a page for that, at particulars.fyi, intentions.fyi and episodes.fyi, and technes.fyi is now held.

## What Changes

- **A landing site at technes.fyi,** served by GitHub Pages from `docs/` on `main`, in the shape of `episodes/docs`: one hand-written `docs/index.html`, with no build step, no JavaScript and no request to another origin. Diagrams are inline SVG, in light and dark.
- **The page is an introduction, not the specification.** The README stays the specification, and the page links to it.
- **The headline is "A habit outlives its reason."** It is the README's Problem section said plainly.
- **The sections** are "One skill, two fates", "Who decided?", "It reports. It never repairs.", "Read by a second reader" and "Start in your terminal", then a footer with the licences.
- **`docs/example/`** holds a small invented example written by released binaries: a technes workspace, and the particulars workspace its skill's claims are in. The person's decision in it is typed by a person.
- **`docs/reasons-figure.py`** redraws the proof figure from the `--json` output of `technes` on that example.
- **`docs/CNAME`, `docs/.nojekyll` and `docs/README.md`** carry the domain, stop GitHub rewriting the example's Markdown, and record the deployment, DNS and regeneration steps.
- **Two README edits:** a one-line pointer to technes.fyi under the title, and *Status* no longer lists a site as later work. Neither changes a rule, so both are made under `technes/0.1`.
- **Outside the repository:** the Pages settings, and DNS for technes.fyi on Cloudflare.

## Capabilities

### New Capabilities

- `landing-site`: what technes.fyi is built from, what it says, and how its claims about the profile and its proof figure are kept true.

### Modified Capabilities

None. No requirement of the profile changes.

## Impact

- A new `docs/` directory and two edits to `README.md`. The tag `v0.1`, and so the declaration, is untouched.
- The proof figure depends on the `--json` output of technes-cli 0.4.0, and the example on particulars 0.26.0. The documentation names both.
- The page quotes counts from technes-cli's `SPEC-FEEDBACK.md`, which go out of date when an item is added or settled there.
- Adding technes to the siblings' family diagrams is a later change in each of their repositories.
