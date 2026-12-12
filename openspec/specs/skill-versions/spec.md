# skill-versions Specification

## Purpose

Keeps each version of a skill fixed, so that what a person approved and what a reason was attached to is what runs, and records how one version replaces another.

## Requirements

### Requirement: A version's files never change
Once a version of a skill is written, none of its files SHALL change, including `SKILL.md` and `technes.yaml`. A change to a skill's instructions, files or reasons SHALL be written as a new version. A version is written once it is in a history that others read or build on; until then whoever wrote it MAY change it.

#### Scenario: A harness improves a skill
- **WHEN** a harness revises the steps of a skill it wrote
- **THEN** it writes a new version and leaves the existing version's files as they were

#### Scenario: A new reason is found
- **WHEN** a claim newly supports an existing skill
- **THEN** the claim is added in a new version's `technes.yaml`, not to the existing version

#### Scenario: A draft is revised on its branch
- **WHEN** a harness revises a version that is only on its own branch
- **THEN** it may change the version's files, and corrects or drops its own acts that name the old digest

### Requirement: A new version names the version it supersedes
Every version of a skill after the first SHALL name the version before it, under the same name, in `technes.yaml` under `supersedes`, by reference, and SHALL name no other version of its own name. A version that replaces nothing SHALL have no `supersedes`.

#### Scenario: A version's lineage is walked
- **WHEN** a reader follows `supersedes` from the newest version of a skill
- **THEN** it reaches each earlier version of that skill in turn, and every version of another skill that any of them superseded, and ends at versions with no `supersedes`

#### Scenario: A version is reached by two routes
- **WHEN** two skills that were split from one version are later merged, and a reader walks the lineage of the result
- **THEN** it reports the version they were split from once

### Requirement: A version may supersede versions of other skills
A version that replaces a skill of another name SHALL name the version it replaces under `supersedes`, by reference. It SHALL name at most one version of each other skill. A first version MAY supersede versions of other skills, and SHALL NOT supersede a version of its own name.

#### Scenario: A skill is renamed
- **WHEN** a writer renames `search-web`, whose newest version is `v3`, to `web-search`
- **THEN** `web-search/v1` names `search-web/v3` under `supersedes`, and the files of `search-web` are unchanged

#### Scenario: Two skills are merged into a new one
- **WHEN** a writer replaces `search-web` and `search-news` with a new skill `search`
- **THEN** `search/v1` names one version of each under `supersedes`

#### Scenario: One skill is merged into another
- **WHEN** a writer folds `search-news/v2` into `search-web`, whose newest version is `v3`
- **THEN** `search-web/v4` names both `search-web/v3` and `search-news/v2` under `supersedes`

#### Scenario: A skill is split
- **WHEN** a writer replaces `search/v2` with two skills, `search-web` and `search-news`
- **THEN** the first version of each names `search/v2` under `supersedes`

#### Scenario: A first version names its own skill
- **WHEN** a validator checks a `v1` whose `supersedes` names a version of the same skill
- **THEN** it reports the version as not conforming

### Requirement: supersedes holds one reference or a list
`supersedes` SHALL be a single version reference when it names one version, and a list when it names two or more. A list SHALL NOT have fewer than two entries or name a version twice.

#### Scenario: One version is superseded
- **WHEN** a version replaces exactly one other
- **THEN** its `supersedes` is a string

#### Scenario: A list of one
- **WHEN** a validator checks a `supersedes` that is a list with one entry
- **THEN** it reports the version as not conforming

### Requirement: Superseding passes nothing on
Superseding a version SHALL NOT change its standing, and SHALL NOT give the new version any standing. The entries in a superseded version's `rests_on` and `drawn_from` SHALL NOT count as reasons of the version that supersedes it. This SHALL hold within a name and across names.

#### Scenario: A standing skill is renamed
- **WHEN** `search-web/v3` is `standing` and a harness writes `web-search/v1` superseding it
- **THEN** `search-web/v3` is still `standing`, and `web-search/v1` has no standing until an act gives it one

#### Scenario: A superseded version's claim is retracted
- **WHEN** a claim named by a superseded version, and not by the version that superseded it, is retracted
- **THEN** the superseded version is stale and the newer one is not

### Requirement: A superseded version is in the workspace
In a workspace, every version named under `supersedes` SHALL be present in that workspace, and a validator SHALL report one that is not. A validator given a skill's own directory SHALL check it on its own, wherever the directory lies. It SHALL check the form of its `supersedes`, and SHALL report a version it cannot look up as unresolved rather than as not conforming.

#### Scenario: A superseded version is missing from its workspace
- **WHEN** a validator checks a workspace in which `v2` names a `v1` that is not there
- **THEN** it reports the missing version as an error

#### Scenario: A copied skill is checked on its own
- **WHEN** a validator checks a skill directory that is in no workspace and whose `supersedes` names a version it cannot look up
- **THEN** it reports the reference as unresolved and does not fail the skill for it

#### Scenario: A skill in a workspace is checked by its own path
- **WHEN** a validator is given the directory of a version inside a workspace, and not the workspace
- **THEN** its verdict is the one it would give for a copy of that directory elsewhere

### Requirement: A version is identified by its path and content
A version SHALL be identified by the skill's path together with a digest of its files, so that two versions of a skill with the same `name` are distinguishable.

#### Scenario: Two versions share a name
- **WHEN** a reader compares two versions of a skill whose `SKILL.md` carry the same `name`
- **THEN** their identifiers differ
