# version-readiness Specification

## Purpose

Says what has to be true before a version of the profile is declared, so that the claim that it can be implemented from its README alone has been tested by someone doing it.

## Requirements

### Requirement: A version is declared only after its text has been implemented
A version of the profile SHALL NOT be declared until a validator has been built from that version's README and the Agent Skills specification alone, and every question the validator raised about the text has been settled. The README's *Status* section SHALL state this condition until the version is declared.

#### Scenario: No validator exists
- **WHEN** a reader looks at *Status* before a validator has been built
- **THEN** it says that the version is not declared, and that a validator built from the text is a condition of declaring it

#### Scenario: A question is still open
- **WHEN** the validator exists and one of the questions it raised has not been settled
- **THEN** the version is not declared

### Requirement: The validator is built from the text alone
Whoever builds the validator SHALL work from the README at a recorded commit and the Agent Skills specification, and SHALL NOT use this repository's `openspec/` directory, its history, or the text or code of another format in the family. The validator's documentation SHALL record the commit and what was read.

#### Scenario: A validator's origin is checked
- **WHEN** a reader opens the validator's documentation
- **THEN** it finds the README commit the validator was built from, and a statement of what the builder read

#### Scenario: The text does not say
- **WHEN** the builder meets a case the README doesn't settle
- **THEN** they choose a reading, record it as feedback, and do not look for the answer in `openspec/` or ask the README's authors

### Requirement: Every gap is recorded
The validator SHALL be accompanied by a list of each point where the text was silent, ambiguous or contradictory. Each item SHALL say what the text says, what the validator decided, and what the text could say instead.

#### Scenario: An item is read
- **WHEN** a maintainer of the profile reads an item
- **THEN** it can be settled in the README without reading the validator's code

### Requirement: The validator covers every rule that can be checked
The validator SHALL check a skill on its own and a workspace with every skill in it, SHALL report each breach of a rule that can be checked from the files, naming the file, and SHALL NOT change any file. Its documentation SHALL list the rules it does not check because they cannot be checked from the files.

#### Scenario: A workspace with a breach is validated
- **WHEN** the validator is run on a workspace in which a version's files were changed after an act named their digest
- **THEN** it reports the breach, naming the file, and exits with a status that says the workspace is not valid

#### Scenario: A rule cannot be checked
- **WHEN** a person wants to know whether a clean report means that every policy named was really theirs
- **THEN** the documentation says that this is not checked

### Requirement: The validator is compared with the specs
After it is built, the validator SHALL be run against the scenarios in `openspec/specs/` that concern validation, standing or lineage. Each disagreement SHALL be recorded as a fault in the README's text or in the validator.

#### Scenario: The validator disagrees with a scenario
- **WHEN** a scenario expects an act to be invalid, and the validator accepts it
- **THEN** the disagreement is recorded, and either the validator is corrected or the README's text is named as the cause

#### Scenario: The builder had not noticed the gap
- **WHEN** a disagreement is traced to the text, and the builder's list has no item for it
- **THEN** an item is added that says it was found by comparison

### Requirement: The README is the authority
The README SHALL decide what the profile requires. Where the validator and the README differ, the validator SHALL NOT be taken as the rule. The README's *Status* section and the validator's documentation SHALL both say so.

#### Scenario: The validator accepts what the README forbids
- **WHEN** the validator reports no breach for a skill that breaks a rule in the README
- **THEN** the skill does not conform, and the validator is corrected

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

