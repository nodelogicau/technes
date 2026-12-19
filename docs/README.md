# technes.fyi

The landing page for technes: one hand-written HTML file, no build step, no
JavaScript, no external requests. Served by GitHub Pages from this `docs/`
directory on `main`, with the custom domain in `CNAME`.

The page is an introduction, not the specification. The README at the root of
this repository is the specification, and the page says nothing it does not.
Outside the terminal section and the generated proof figure, it names no field
or CLI verb.

`.nojekyll` stops a branch deployment from running Jekyll, which would turn the
example's `SKILL.md`, a Markdown file with front matter, into a page. With it,
every file under `example/` is served as committed.

## Deployment

Repository settings → Pages: source **Deploy from a branch**, branch `main`,
folder `/docs`, custom domain `technes.fyi`, **Enforce HTTPS** once the
certificate is issued. The repository's homepage is https://technes.fyi.

## DNS (Cloudflare, for technes.fyi)

Apex `A` records, all four GitHub Pages addresses, DNS-only (grey cloud) so
GitHub can issue the certificate:

```
technes.fyi.  A  185.199.108.153
technes.fyi.  A  185.199.109.153
technes.fyi.  A  185.199.110.153
technes.fyi.  A  185.199.111.153
```

Optional: `www` as a `CNAME` to `nodelogicau.github.io` (GitHub redirects it
to the apex once the custom domain is set).

Every subdomain is deliberately left free.

## The example

`example/` holds two real workspaces, written by technes-cli 0.4.0 and
particulars 0.26.0 on 18 December 2026. Nothing in either is hand-edited.

- `example/knowledge` is a particulars workspace with two claims about a search
  tool: that it returns only its first 100 results without saying so, and that
  it can restrict a query to a date range.
- `example/practice` is a technes workspace for one person, with one skill,
  `search-web`, whose `SKILL.md` is the README's own example. Version 1 rests on
  both claims and was drawn from a run. A harness drafted it and put it on trial,
  the person made it standing practice, and then the first claim was retracted
  because the tool gained a cursor. The skill is stale, and still standing.

It is invented. Ada is `https://example.com/ada`, the harness is
`example-harness`, and the run is `https://example.com/runs/4821`; none of them
exists. Ada's decision was typed at a terminal by whoever built the example,
not by a program: `technes decide` needs a terminal and has no option that
gives the answer, and the profile's point is that a person makes that act.

technes has no option to fix the clock, so the times in the example are those
at which it was built. It was built with:

```sh
export ADA=https://example.com/ada DKF_HARNESS=example-harness \
  TECHNES_HARNESS=example-harness TECHNES_AUTHOR=https://example.com/ada
K=docs/example/knowledge P=docs/example/practice

particulars init $K --author "$ADA" --harness example-harness \
  --base-uri https://example.com/particulars/
particulars --workspace $K particular define --label "Ada" --uri "$ADA"
particulars --workspace $K particular define --label "the search tool" \
  --uri https://example.com/tools/search
particulars --workspace $K claim assert --subject https://example.com/tools/search \
  --content "The search tool returns only its first 100 results, and does not say when it has stopped there." \
  --evidential observed --document https://example.com/runs/4821 --topic search
particulars --workspace $K claim assert --subject https://example.com/tools/search \
  --content "The search tool can restrict a query to results published within a date range." \
  --evidential observed --document https://example.com/runs/4821 --topic search

# search-web/ holds the README's example SKILL.md, and nothing else
technes init $P --person "$ADA"
technes --workspace $P draft search-web \
  --rests-on clm_01a28b88-6bea-7098-83f8-ea1441752a28 \
  --rests-on clm_01a28b88-6bf3-7a3d-a883-53583f03cae8 \
  --drawn-from https://example.com/runs/4821
technes --workspace $P trial search-web/v1
```

Then a person, at a terminal, ran this and typed `standing`:

```sh
technes --workspace docs/example/practice decide search-web/v1 \
  --claims docs/example/knowledge
```

And the first claim was retracted:

```sh
particulars --workspace $K retract clm_01a28b88-6bea-7098-83f8-ea1441752a28 \
  --author "$ADA" \
  --reason "The search tool gained a cursor, and now returns every result a page at a time."
```

To check it:

```sh
technes --workspace docs/example/practice stale --claims docs/example/knowledge
technes validate docs/example/practice
particulars --workspace docs/example/knowledge validate
```

Re-running the build produces workspaces with different ids and times, and the
skill's claims would have to be given the new ids. The committed example is the
one the figure was drawn from; do not rebuild it to regenerate the figure.

## Regenerating the proof figure

The figure in the proof section is a static SVG rendered from the binary's own
output on `example/`, by `reasons-figure.py`:

```sh
python3 docs/reasons-figure.py
```

The script runs `technes show search-web --history --json` and
`technes stale --json` on `example/practice`, with `--claims` set to
`example/knowledge`, and rewrites the SVG between the `REASONS-FIGURE` markers
in `index.html`. It draws no ids or digests. With the same binary the result is
byte-identical; with a newer binary the version written into the figure changes,
which is the signal to re-read the caption, which names the version too.

## Before publishing an edit

- Read every sentence of prose against the README's Problem, Purpose, Approach,
  Standing, Staleness, Relation to Other Formats, Design Principles and Status
  sections. None may suggest that staleness changes a skill's standing, or that
  a record can prove who made a decision.
- Tally technes-cli's `SPEC-FEEDBACK.md`: the items before "Raised by the
  writer and the readers" and how many of them end **Settled.**, and the items
  after it, which are open. Check the proof section's counts, and the open
  count in *Today*.
- Run the terminal section's commands in an empty directory, with a skill in
  `../search-web` and claims in `../knowledge`.
- Check the footer's licence sentence against both `LICENSE` files and the
  README's License section.
- Load the page with the network inspector open: one request, no script.
