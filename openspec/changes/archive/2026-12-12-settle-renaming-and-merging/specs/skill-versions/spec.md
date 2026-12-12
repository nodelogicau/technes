## ADDED Requirements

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

## MODIFIED Requirements

### Requirement: A new version names the version it supersedes
Every version of a skill after the first SHALL name the version before it, under the same name, in `technes.yaml` under `supersedes`, by reference, and SHALL name no other version of its own name. A version that replaces nothing SHALL have no `supersedes`.

#### Scenario: A version's lineage is walked
- **WHEN** a reader follows `supersedes` from the newest version of a skill
- **THEN** it reaches each earlier version of that skill in turn, and every version of another skill that any of them superseded, and ends at versions with no `supersedes`

#### Scenario: A version is reached by two routes
- **WHEN** two skills that were split from one version are later merged, and a reader walks the lineage of the result
- **THEN** it reports the version they were split from once
