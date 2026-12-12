## MODIFIED Requirements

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
