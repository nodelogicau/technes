## 1. The example

- [x] 1.1 Build `docs/example/knowledge` with particulars: the claim that the search tool returns only its first hundred results, and a second claim that will still hold
- [x] 1.2 Build `docs/example/practice` with technes for `https://example.com/ada`: draft `search-web`, resting on both claims and drawn from an `example.com` run, then put it on trial
- [x] 1.3 **A person, at a terminal:** run `technes decide search-web/v1` on the example and type `standing`
- [x] 1.4 Retract the first claim, with the reason that the tool gained a cursor
- [x] 1.5 Confirm that `technes stale --json` names only that claim, that the skill is still standing, and that both workspaces validate

## 2. The figure

- [x] 2.1 Read the output of `show search-web --history --json` and `stale --json`, and note any value that depends on when or where it is run
- [x] 2.2 Write `docs/reasons-figure.py` to rewrite the SVG between the `REASONS-FIGURE` markers
- [x] 2.3 Confirm that a second run changes nothing

## 3. The page

- [x] 3.1 `docs/index.html`: head, styles from episodes.fyi with the plum accent, and a comment saying how the figure is regenerated
- [x] 3.2 Hero, with its diagram and credit
- [x] 3.3 "One skill, two fates", with its diagram and three cards
- [x] 3.4 "Who decided?", with its diagram
- [x] 3.5 "It reports. It never repairs.", with the family diagram
- [x] 3.6 "Read by a second reader", with the counts and the generated figure
- [x] 3.7 "Start in your terminal", with each command run as written
- [x] 3.8 Footer

## 4. Supporting files

- [x] 4.1 `docs/CNAME` and `docs/.nojekyll`
- [x] 4.2 `docs/README.md`: Pages settings, DNS, how the example was built and by which versions, the figure command, and the checks to make before publishing an edit
- [x] 4.3 `README.md`: the pointer under the title, and *Status*

## 5. Verify

- [x] 5.1 No script and no external resource in the source, and one request in the network inspector
- [x] 5.2 Both colour schemes, with contrast of at least 4.5:1, and 360 pixels wide
- [x] 5.3 Every link resolves, and the family diagram's arrows are as the spec says
- [x] 5.4 Read each sentence about the profile against the README
- [x] 5.5 Tally `SPEC-FEEDBACK.md` against the page's counts, and compare the licences

## 6. Deploy

- [x] 6.1 Merge to `main`
- [x] 6.2 Turn on Pages: deploy from `main`, `/docs`, custom domain `technes.fyi`
- [x] 6.3 Cloudflare: four apex `A` records, DNS-only, to 185.199.108.153, 185.199.109.153, 185.199.110.153 and 185.199.111.153
- [x] 6.4 When the certificate is issued, enforce HTTPS. Confirm that https://technes.fyi serves the page and the example's `SKILL.md` as committed
- [x] 6.5 Set the repository's homepage to https://technes.fyi
- [x] 6.6 Archive the change and sync its spec
