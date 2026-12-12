## ADDED Requirements

### Requirement: An act says whose it is without ambiguity
An act's `source` SHALL have at least one of `author` and `harness`, MAY have `model`, and SHALL have no other key. `author`, `harness` and `model` SHALL NOT be fields of the act itself. `model` SHALL NOT be there without `harness`. `author`, `harness`, `model` and `policy` SHALL each be a string that is not blank when present. A file that breaks any of these SHALL NOT be treated as an act. Any other field the profile does not define SHALL be ignored, and a validator SHOULD warn about it. A writer SHALL write `harness` on every act that no individual performed by hand.

#### Scenario: harness is misspelt
- **WHEN** a `standing` act's `source` has the person as `author` and `harnes: claude`
- **THEN** a validator reports a breach, and the version is not `standing`

#### Scenario: harness is outside source
- **WHEN** a `standing` act's `source` has only the person as `author`, and the act has `harness: claude` beside `source`
- **THEN** a validator reports a breach, and the version is not `standing`

#### Scenario: A model is named without a harness
- **WHEN** a `standing` act's `source` has the person as `author`, a `model` and no `harness`
- **THEN** a validator reports a breach, and the version is not `standing`

#### Scenario: harness is empty
- **WHEN** an act's `source` has `harness: ""`
- **THEN** a validator reports a breach, and the file is not an act

#### Scenario: An act carries a note
- **WHEN** a `retired` act has a field `note` that says why the trial failed
- **THEN** the act counts, and a validator may warn about the field

#### Scenario: policy is misspelt
- **WHEN** a harness writes a `standing` act that has `polcy` where `policy` was meant
- **THEN** the act is invalid, and the version is not `standing`

## MODIFIED Requirements

### Requirement: A harness may draft and try a skill
A harness SHALL be allowed to write `drafted`, `trial` and `retired` acts for versions it wrote, as long as no act by the person or under their policy has been made for that version. It SHALL NOT write one on its own initiative for a version it did not write, and MAY when the person asks. A version is a harness's own when the `source` of its first act has the same `harness` as its own act would, and the same `author` or none in both. Where that can't be told, the harness SHALL treat the version as not its own. This is a rule for writers: a validator SHALL NOT report an act for breaking it, and the act is valid.

#### Scenario: A harness writes a new skill
- **WHEN** a harness writes a new skill version
- **THEN** it may record it as `drafted`, then `trial`, without the person's act

#### Scenario: A trial fails
- **WHEN** a harness wrote a version, put it on `trial`, and finds that it doesn't work
- **THEN** it may write a `retired` act for it without the person's act or a policy

#### Scenario: A harness returns in a new session
- **WHEN** the first act of an undecided version names the same `harness` and `author` as a harness would now write
- **THEN** that harness may write a `trial` or `retired` act for it

#### Scenario: Another harness retires an undecided version
- **WHEN** one harness drafted a version the person has not decided about, and another writes a `retired` act for it
- **THEN** the act is valid, the version is `retired`, and a validator reports nothing about who wrote the version

#### Scenario: A harness meets a version it did not write
- **WHEN** a harness finds fault with an undecided version whose first act names another harness
- **THEN** it tells the person, and writes a `retired` act only if they ask

### Requirement: Anyone else is bound as a harness is
Anyone who writes to a workspace and is not its person SHALL be bound by the rules that bind a harness. They MAY write `drafted`, `trial` and `retired` acts for versions they wrote that the person has not decided about. They SHALL NOT make a version `standing`, or change the standing of a version the person has decided about, except under a policy that person set. Someone who performs an act by hand SHALL be its `author`, and the act SHALL NOT need a `harness`.

#### Scenario: A colleague retires a standing skill
- **WHEN** a version is `standing` by the person's act, and a colleague writes a `retired` act for it under their own name that names no policy
- **THEN** a validator reports the act as invalid, and the version is still `standing`

#### Scenario: A colleague contributes a skill
- **WHEN** a colleague writes a new version in the person's workspace and puts it on `trial`
- **THEN** the act is valid, and making the version `standing` remains the person's decision

#### Scenario: A colleague acts by hand
- **WHEN** a colleague puts a version they wrote on `trial` with a button, and the act has them as `author` and no `harness`
- **THEN** the act is valid, and it is not the person's decision
