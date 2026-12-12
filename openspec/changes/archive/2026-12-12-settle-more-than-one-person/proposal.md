## Why

A workspace has one `person`, and the README leaves open whose act makes a
skill the standing practice of a team. The answer follows from what standing
is: a practice is someone's because they took it up, and a team can't take
anything up except through the people in it. The README should say so, and say
how people who work together use the profile. It also leaves two gaps: what a
colleague may do in someone's workspace, and what happens when `person` is
edited, which today would silently undo every decision that person made.

## What Changes

- **A workspace records one person's practice, by design.** `person` names one
  individual, never a team, a role or a harness. Two people have two
  workspaces, and the same skill can be `standing` in one and not in the other.
- **Anyone else is in the harness's position.** A colleague may write versions,
  and may draft, try and retire their own until the person has decided about
  them. They can't make a skill standing practice, or undo a decision, except
  under a policy the person set.
- **`person` doesn't change** once the workspace has an act. Someone taking over
  starts a workspace of their own and brings the skills in.
- **How a team works is described,** informatively: share the skills, and let
  each person decide. Someone who wants to follow the team sets a policy that
  says so, and it is still their decision.
- The open question is removed from *Status*.

No file, field or validity rule changes. Every workspace that is valid under the
current draft, and whose `person` is an individual, stays valid.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `skill-standing`: adds that a workspace records one person's practice, that
  anyone else is bound as a harness is, and that the person of a workspace
  doesn't change.

## Impact

- `README.md`: *Standing* (*Whose act it is*, with a new section), the
  workspace's `technes.yaml`, and *Status*.
- It leaves one open question in *Status*, which belongs to episodes and which
  nothing in the profile depends on.
