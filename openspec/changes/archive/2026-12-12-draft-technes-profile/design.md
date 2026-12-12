## Context

technes is a profile of Agent Skills, written for the family whose reasoning
is in Forgetting §8 and §9. Three external constraints shape it:

- **Agent Skills** restricts frontmatter `metadata` to a map of string to
  string, and requires a skill's `name` to match its directory name.
- **The MCP Skills extension** (SEP-2640) binds a host's approval of a skill
  to the digests of all its files: any change to any file revokes the
  approval. Hosts fetch files lazily and may not assume a listing is complete.
- **The family's formats** are coupled only by reference, and each is
  implementable alone. episodes in particular restates DKF's rules so it can
  stand without it.

## Goals / Non-Goals

**Goals:**
- A conforming skill is an ordinary Agent Skill to anything that doesn't know
  technes, and loads unchanged over the MCP Skills extension.
- Reasons travel with the skill; standing does not.
- The one step that is the person's, making a skill standing practice, is
  checkable by a validator.

**Non-Goals:**
- The registry server, a bench and a landing site.
- Rules for when a harness should write a skill or a reason. Like episodes'
  *When an episode is recorded*, those are practices, not conformance.
- Trust in skill content. The MCP Skills extension already treats served
  skills as untrusted input; technes adds provenance, not trust.

## Decisions

**Reasons in a sidecar file, not in `metadata`.** `rests_on` and
`drawn_from` are lists of references, and `metadata` holds only strings.
Encoding lists into a string (comma-joined, or JSON in a string) would be
valid but unreadable and fragile. A `technes.yaml` at the skill root is an
ordinary supporting file: Agent Skills ignores it, the MCP extension lists and
digests it with the rest, and it travels wherever the skill is copied. The
frontmatter carries only the declaration string. Alternative considered:
encoded strings in `metadata`, rejected for readability.

**Standing outside the skill.** If standing were a field in the skill, moving
a skill from trial to standing practice would change a file, revoke every
host's approval, and break the rule that a version's files never change.
Standing therefore lives in a technes workspace as acts, which is also where
the family keeps the history of a decision (intentions records a selection as
an act). Alternative considered: a status field in `technes.yaml`, rejected
for both reasons.

**Reasons fixed per version.** A reason found after a version is written goes
into the next version. This keeps a version's approval and its stated
reasons in step: what the person approved is what it said it rested on.
The cost is more versions; the benefit is that a version can't silently gain
justification it didn't have when approved. Alternative considered: reasons
as separate appended records outside the skill, rejected because the reasons
would then not travel with the skill.

**Versions laid out to keep the name rule.** Agent Skills requires the
directory to match `name`, so a version can't be a directory named `v2`
holding `SKILL.md`. In a workspace a version lives at
`skills/<name>/v<n>/<name>/`, which keeps the rule and maps to an MCP skill
path whose prefix is `<name>/v<n>` and whose final segment is the name, as
SEP-2640 requires. The README fixes this layout; implementations may serve
the newest standing version under a shorter path.

**Staleness is reported, never acted on.** A retracted claim is a breakdown
for the person to judge, as the paper's *quiet until breakdown* asks. A
validator that changed standing on its own would be the harness deciding.
A missing source is not staleness, matching episodes, where a gone source
keeps its record and is reported as unavailable.

**The workspace follows the family's layout.** One YAML file per act, a
`technes.yaml` declaring the workspace, monthly sharding and an index, each
restated in the README in full, as episodes does, rather than inherited from
DKF by reference.

## Risks / Trade-offs

- [The harness recording its own uses of a skill as episodes may run into
  episodes' self-attested-act rules, which require explicit attestation by the
  standpoint] → The profile only references episodes; whether a harness's
  record of its own skill use is a reference episode, an inline note or a
  self-attested act is for episodes to say. The README treats it as
  informative and records the question as an open issue for episodes.
- [Fixed reasons per version produce many versions for small changes] →
  Supersession keeps them walkable, and retired versions stay out of a
  registry's listing.
- [The `skills/<name>/v<n>/<name>/` layout is awkward to read] → It is the
  price of keeping Agent Skills' name rule. A registry can present the newest
  standing version under `<name>` alone.
- [A person may never act, leaving skills on trial forever] → Policies exist
  for this: the person can set one under which trial skills become standing.
  The profile requires the policy to be named, not that the person act every
  time.

## Open Questions

- The exact field names and shape of a standing act (`act`, `skill`,
  `standing`, `author`, `policy`, `timestamp`) are settled while drafting the
  README; they don't change the capabilities.
- Whether `drawn_from` should allow references to things other than episodes
  (a conversation URL with no episode recorded) can be settled in a later
  change.
