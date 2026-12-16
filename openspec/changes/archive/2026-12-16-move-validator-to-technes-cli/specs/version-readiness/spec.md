## MODIFIED Requirements

### Requirement: A declared version is the tagged text
Once a version is declared, the README SHALL say so near its title and SHALL NOT describe that version as a draft. It SHALL state that the text at that version's tag in this repository is the declaration, and that a later edit to the default branch does not change what the version means. The *Status* section SHALL say how the condition for declaring it was met, and link to the validator and to the questions it raised as they were at that version's tag. Where the validator has since moved to another repository, *Status* SHALL say where, and SHALL say that questions raised there since are not settled by the declared version.

#### Scenario: A reader opens the README
- **WHEN** the first screen of the README is read after `technes/0.1` is declared
- **THEN** it says that the document declares `technes/0.1` and names the tag `v0.1`, and no line says that no version is declared

#### Scenario: The count is checked
- **WHEN** the number of questions in *Status* is compared with the items in `SPEC-FEEDBACK.md` at the tag
- **THEN** the numbers agree, and every item says how it was settled

#### Scenario: The text changes after the tag
- **WHEN** an informative note is added to the README on `main` after `v0.1` is tagged
- **THEN** `technes/0.1` is still the text at the tag, and the README says so

#### Scenario: The validator has moved
- **WHEN** a reader follows the links in *Status* after `cli/` is removed from `main`
- **THEN** they reach the validator and its 41 questions at tag `v0.1`, and *Status* names `technes-cli` as where the tool is now, with its later questions marked as open
