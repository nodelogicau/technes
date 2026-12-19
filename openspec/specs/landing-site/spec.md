# landing-site Specification

## Purpose

What technes.fyi is built from, what it says, and how its claims about the profile and its proof figure are kept true.

## Requirements

### Requirement: The site is one static file with no build and no external request
The site SHALL be a single hand-written `docs/index.html`, served by GitHub Pages from `docs/` on `main`. The file SHALL contain no `<script>` element and SHALL load no resource from another origin. All diagrams SHALL be inline SVG.

#### Scenario: The page is loaded
- **WHEN** `index.html` is opened in a browser with the network inspector recording
- **THEN** the only request is for the document itself, and no script runs

### Requirement: The repository carries what deployment needs
`docs/CNAME` SHALL contain exactly `technes.fyi`. `docs/.nojekyll` SHALL exist, so that the example's files are served as written. `docs/README.md` SHALL record the Pages settings and the DNS records.

#### Scenario: The example's skill is requested
- **WHEN** the example's `SKILL.md` is fetched from the published site
- **THEN** the response is the committed file, byte for byte

### Requirement: The page is legible in both colour schemes and at phone width
Colours SHALL be CSS custom properties on `:root`, redefined under `prefers-color-scheme: dark`, and every SVG SHALL take its colours from them. Text SHALL have a contrast ratio of at least 4.5:1 in both schemes. At 360 CSS pixels wide the page SHALL NOT scroll horizontally, and a wider diagram SHALL scroll within its own container. That something is stale SHALL be said in words and not by colour alone.

#### Scenario: The system theme changes
- **WHEN** the operating system switches between light and dark
- **THEN** the page and every diagram stay legible, with no colour left from the other scheme

#### Scenario: The page is opened on a phone
- **WHEN** the page is loaded at 360 pixels wide
- **THEN** the body doesn't scroll horizontally, and every diagram can be reached by scrolling its container

### Requirement: The hero states the problem and gives two ways on
The hero SHALL carry the headline "A habit outlives its reason.", a lead that says `technes/0.1` is declared, a primary call to action linking to the start section, and a secondary one linking to the README on GitHub. A muted line SHALL credit the sources.

#### Scenario: A reader follows the second call to action
- **WHEN** "Read the spec" is activated
- **THEN** the browser lands on the README of `github.com/nodelogicau/technes`

### Requirement: The page carries its sections in order
After the hero the page SHALL present, in this order: "One skill, two fates"; "Who decided?"; "It reports. It never repairs."; "Read by a second reader"; "Start in your terminal"; and a footer.

#### Scenario: The headings are listed
- **WHEN** the `<h2>` elements are read in document order
- **THEN** they are those five titles, in that order

### Requirement: The family diagram shows no reference into technes
The family diagram SHALL show particulars, episodes, intentions and technes, with each sibling linked to its site. It SHALL show a skill citing claims and episodes. It SHALL NOT show a reference into technes, or one between technes and intentions. Its caption SHALL link forgetting.fyi.

#### Scenario: The arrows are traced
- **WHEN** every arrow in the family diagram is followed
- **THEN** none ends at technes, and none joins technes and intentions

### Requirement: The page says nothing the specification does not
Every statement the page makes about the profile SHALL be true of the README on `main` when the page is published. Outside "Start in your terminal" and the generated figure, the page SHALL NOT name a field or a CLI verb. It MAY use *stale* and *standing practice* as the README's Purpose and Approach do. It SHALL NOT suggest that staleness changes a skill's standing, or that a record can prove who made a decision.

#### Scenario: The page is checked against the README
- **WHEN** each sentence about the profile is read against the README
- **THEN** none says something the README does not

### Requirement: The proof figure is drawn from real output and can be regenerated
The proof section SHALL contain a figure drawn from the `--json` output of a released technes binary, run on an invented example committed under `docs/example/`. A script under `docs/` SHALL rewrite the figure between marker comments and touch nothing else. The caption SHALL name the CLI version and say that the example is invented. The figure SHALL NOT show ids.

#### Scenario: The figure is regenerated
- **WHEN** the documented command is run on the committed example with the named CLI version
- **THEN** `index.html` is unchanged, byte for byte

#### Scenario: One reason of two is withdrawn
- **WHEN** the figure is read
- **THEN** it shows which reason was withdrawn and which still holds, and that the skill is still standing

### Requirement: The example is written by the tools, and its decision by a person
The example SHALL be written by released `technes` and `particulars` binaries and SHALL NOT be edited by hand. The act that makes its skill standing SHALL be written by `technes decide`, with the answer typed by a person at a terminal. `docs/README.md` SHALL record the commands, the versions, and that the person in the example is invented.

#### Scenario: The example is validated
- **WHEN** `technes validate` and `particulars validate` are run on the example's workspaces
- **THEN** neither reports an error

#### Scenario: An agent builds the example
- **WHEN** the build reaches `technes decide`
- **THEN** the agent stops and asks a person to run it, and doesn't supply the answer

### Requirement: The second-reader account agrees with the implementation's record
The proof section SHALL say how many questions building the validator raised and how many of those are settled, and how many more the rest of the tool raised and how many of those are open. The counts SHALL equal those in technes-cli's `SPEC-FEEDBACK.md` at publication, and the section SHALL link to that file.

#### Scenario: The counts are tallied
- **WHEN** the items in the feedback file are counted, by section and by whether each is settled
- **THEN** the page's counts match

### Requirement: The footer's licence statement agrees with the repositories
The footer SHALL say that the specification is released under CC0 1.0 and the CLI under the MIT License.

#### Scenario: The licences are compared
- **WHEN** the footer is read with the `LICENSE` files of this repository and of technes-cli
- **THEN** all agree

### Requirement: The README points at the site
`README.md` SHALL carry a one-line pointer to technes.fyi near its title, and its *Status* section SHALL NOT list a site as later work.

#### Scenario: A reader opens the README
- **WHEN** the first screen of the README is read
- **THEN** the pointer to technes.fyi is visible
