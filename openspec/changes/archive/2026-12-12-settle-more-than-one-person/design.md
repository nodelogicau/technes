## Context

A decision is the person's own act (`source.author` equals the workspace's
`person`, with no harness) or an act under a policy that person set. Every rule
about standing is written in terms of that one person.

The family offers two precedents. particulars lets many authors write in one
workspace, because a claim is about its subject and not about who holds it.
intentions names a `subject` on every object, so that one workspace can hold
several people's plans, because planning a meeting means seeing everyone's
time. Standing is like an intention in being someone's own, and unlike it in
that nothing needs two people's standing side by side.

## Goals / Non-Goals

**Goals:**
- Say whose practice a workspace records, so that no reader has to guess.
- Keep "the person decides" meaning a person.
- Give people who work together a way to share skills.

**Non-Goals:**
- Voting, approval chains, or roles.
- An organisation's control over what its people's harnesses may run. That is
  for hosts and whoever administers them.

## Decisions

**One person for each workspace.** It is what the draft already does. This
change makes it a decision rather than an omission.

Alternatives considered:
- *A `subject` on every act, as in intentions.* This is the strongest
  alternative. One workspace could hold one copy of each skill and each
  person's standing for it. But "what is this version's standing?" would stop
  having an answer without asking "for whom?", and every reader, index entry
  and policy would carry that question, for the sake of saving copies. If
  shared workspaces turn out to be common, it can come in a later version of
  the profile, which changes what an act means and so needs a new version
  anyway.
- *A list of people, any of whom can decide.* One person's `standing` would
  then be another's, who never took it up. It also makes "what the person
  decided, only the person changes" meaningless, since any of them could undo
  any other.
- *A team as the `person`.* A team performs no act. Whoever writes it is a
  person acting as the team, and the record would hide who.

**Teams adopt by policy.** A policy is something the person decided in advance,
and "what my team adopts, I adopt" is such a thing. It keeps the team's process
entirely outside the profile, and it keeps the decision the person's: they set
it, and can withdraw it.

**A colleague is bound as a harness is.** The rules speak of a harness, but the
reasoning is about anyone who isn't the person. A validator already treats the
two alike, since it only asks whether an act is a decision. The text should
say it.

**`person` is fixed once there is an act.** The person's own acts are valid
because their `author` equals `person`. Edit `person`, and each of them
becomes invalid, and every standing practice with them. Handing a workspace
over would also make one person's decisions look like another's. So a new
person means a new workspace, and bringing the skills in is already defined.
When only the person's URI has changed, the old one still identifies them, and
they go on using it.

## Risks / Trade-offs

- [A team keeps a copy of each shared skill for each person, and the copies can
  drift] → Each copy names its source in `adapted_from`, with a digest. A
  person who needs no record of their own can be served the team's skills by a
  server and leave the decision to their host.
- [Nobody can ask "what is this team's standing practice?"] → Right, as far as
  the profile goes. A tool can read several people's workspaces and report what
  they share.
- [A person edits `person` anyway] → A validator reports their own `standing`
  acts as invalid, so it doesn't pass unnoticed.
- [A validator can't tell whether `person` names an individual] → It is a rule
  for writers.

## Open Questions

None.
