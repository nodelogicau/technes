## ADDED Requirements

### Requirement: A declared version is the tagged text
Once a version is declared, the README SHALL say so near its title and SHALL NOT describe that version as a draft. It SHALL state that the text at that version's tag in this repository is the declaration, and that a later edit to the default branch does not change what the version means. The *Status* section SHALL say how the condition for declaring it was met, and link to the validator and to the questions it raised.

#### Scenario: A reader opens the README
- **WHEN** the first screen of the README is read after `technes/0.1` is declared
- **THEN** it says that the document declares `technes/0.1` and names the tag `v0.1`, and no line says that no version is declared

#### Scenario: The count is checked
- **WHEN** the number of questions in *Status* is compared with the items in `SPEC-FEEDBACK.md`
- **THEN** the numbers agree, and every item says how it was settled

#### Scenario: The text changes after the tag
- **WHEN** an informative note is added to the README on `main` after `v0.1` is tagged
- **THEN** `technes/0.1` is still the text at the tag, and the README says so

### Requirement: The README says which edits need a new version
The README SHALL state that an edit names a new version of the profile when it would change whether a skill or a workspace that follows the declared version is valid, the digest of a version, or a version's current standing, or would make a reader of the declared version misread a file. It SHALL state that any other edit, such as a clarification or an informative note, may be made under the declared version.

#### Scenario: A file is to be left out of the digest
- **WHEN** a change would leave one more file name out of the version digest
- **THEN** the statement says that it needs a new version, even though every file stays valid

#### Scenario: A passage is made clearer
- **WHEN** a change rewords a rule, and no verdict, digest or standing differs
- **THEN** the statement allows it under the declared version

### Requirement: Declaring changes no rule
Declaring a version SHALL NOT change any normative rule. A skill or workspace SHALL get the same verdict from the text before the declaration and from the declared text.

#### Scenario: The validator is run before and after
- **WHEN** the validator's tests are run on the README before and after the declaration
- **THEN** they pass both times, with no change to the validator
