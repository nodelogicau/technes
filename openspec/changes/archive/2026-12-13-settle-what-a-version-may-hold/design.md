## Context

An act names a version by its path and the digest of its files. When the files differ,
the act is about other files and gives the ones there no standing. This is what makes
"what a person approved is what runs" true, and it makes every added file matter.

Some files get in without anyone deciding so. A desktop adds its own when it shows a
directory. Running a bundled script can leave `__pycache__`. Version control often
ignores both, so the digest differs between a working copy and a clone. An act that was
shared with a digest from the working copy is wrong for good, since it can't be changed.

## Goals / Non-Goals

**Goals:**
- Looking at a skill doesn't change its standing.
- Nothing that could change what a skill does is left out of its digest.
- What a validator looks at in a reference is clear.

**Non-Goals:**
- A list of files to ignore that a workspace can configure. Two readers would then
  give one version two digests.
- Finding every credential. Nothing can.

## Decisions

**Leave out three names, exactly.** `.DS_Store`, `Thumbs.db` and `desktop.ini` hold how
a desktop shows a directory. Leaving them out would open a hole if a skill could use
one, so they are not part of the version: a reader doesn't serve or use them. A
validator warns that one is there, so that nobody relies on it by mistake.

Alternatives considered:
- *Count everything, as now.* It is the simplest rule, and opening a folder ends a
  skill's standing.
- *Leave out every name that begins with a dot,* as under `acts/`. There such a file
  does nothing. Here it can be a script or a configuration the skill reads, and it
  could change after the person approved it.
- *Leave out what version control ignores.* The digest would depend on settings
  outside the version, some of them on one person's machine.

**`__pycache__` counts.** Python runs what is in it in place of the script beside it, so
leaving it out would let approved code be replaced unseen. It is put right by deleting
it. The advice is to run scripts in a way that doesn't write there.

**Only regular files with UTF-8 paths.** The validator already reads it so. A link or a
pipe has no bytes of its own to digest, and a line of the digest is UTF-8. No
normalising, because it would need a Unicode version and could make two files one.

**Warn about strays under `skills/`, and refuse a stray skill.** A `SKILL.md` in the wrong
place is a skill with no standing that a host may load. A `README.md` is harmless, and
so is `v02/`, except that it may be a mistake, hence the warning. A `SKILL.md` deeper
inside a version is one of that version's files and not a skill here.

**Stop where the digest doesn't match.** The files there are not the ones the version
replaced, so what they supersede is no part of its lineage. It also makes "the walk
always ends" true without a condition.

**`adapted_from` stays opaque.** An entry in the form of a version reference may name a
version in someone else's workspace, and nothing in it tells which. A breach would be
wrong there. Comparing the two fields of one file needs no looking up, so that is a
warning: the two say different things about one version, and neither does harm.

**May warn about access, never a breach.** Whether a string grants access is a guess. A
shared version can't be changed, so a breach could never be put right. The warning
gives the field and the entry's place, because a validator's output is often kept in a
log that more people can read than the skill. The validator warns about a URL with a
password, or with a query parameter whose name is one commonly used for a token or a
signature.

## Risks / Trade-offs

- [Some other desktop adds a file of its own] → It counts, and shows as a breach until it
  is deleted. Another name can be added in a later version of the profile.
- [A skill has a real `desktop.ini`, for use on Windows] → It isn't part of the version.
  A template can have another name.
- [A digest of a served skill is computed by a host that counts one of the three] → The
  text says that a server doesn't list them.

## Open Questions

None.
