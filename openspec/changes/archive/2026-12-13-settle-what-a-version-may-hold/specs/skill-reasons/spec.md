## MODIFIED Requirements

### Requirement: A reference grants no access
A writer SHALL NOT put in `technes.yaml` a reference that gives whoever holds it access to what it names, such as a share link, a signed URL or a URL containing a credential. This SHALL apply to `rests_on`, `drawn_from` and `adapted_from` alike. A validator MAY warn about a reference that looks as if it grants access. It SHALL NOT report one as a breach, and SHALL NOT repeat the reference in the warning.

#### Scenario: A conversation has a share link
- **WHEN** a writer has both a share link to a conversation, which opens it for anyone, and a URL that asks the reader to sign in
- **THEN** it does not write the share link, and may write the other

#### Scenario: Only a link that grants access exists
- **WHEN** the only URL a writer has for a record grants access to it
- **THEN** it writes an identifier that names the record without opening it, or leaves the entry out

#### Scenario: A URL has a password in it
- **WHEN** an entry of `drawn_from` is a URL with a user name and a password in it
- **THEN** a validator may warn, giving the field and the entry's place and not the URL, and the skill is valid
