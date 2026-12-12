## 0. Before starting

- [x] 0.1 Read the episodes README: *Source and timestamp* (references),
  `standpoint`, *Self-attested acts*, *Redaction*, `source_status`, *File
  Layout* and *Sharding*.
- [x] 0.2 Read the particulars README: `DCLAIM`, `basis`, *Retraction* and
  *File Layout*.
- [x] 0.3 Read the Agent Skills specification and SEP-2640: `metadata`,
  `name`, skill paths, resources and digests.

## 1. README skeleton

- [x] 1.1 The Problem, Purpose and The Approach, citing Forgetting §8 and §9
  for the reasoning.
- [x] 1.2 Conformance: normative and informative text, and what a writer,
  reader and validator must do.

## 2. The skill

- [x] 2.1 Declaration: `metadata.technes`, its string form, and an example.
- [x] 2.2 `technes.yaml`: `rests_on`, `drawn_from`, `supersedes`, with field
  order and an example; references only, never copies.
- [x] 2.3 Versions: immutability, identity by path and digest, and the
  `skills/<name>/v<n>/<name>/` layout with its MCP path.

## 3. The workspace

- [x] 3.1 Standing acts: fields, the four standings, append-only rules, the
  current standing, and the person-or-policy rule for `standing`.
- [x] 3.2 Retirement keeps the trace.
- [x] 3.3 File layout: `technes.yaml`, one file per act, monthly sharding and
  index, restated in full.

## 4. Reading

- [x] 4.1 Staleness: retracted claims, reported not acted on; unresolved and
  unavailable references are not staleness.
- [x] 4.2 Relation to other formats (informative): particulars, episodes,
  intentions, and serving over the MCP Skills extension.

## 5. Close

- [x] 5.1 Design Principles, Status (draft, no version declared),
  References, License.
- [x] 5.2 Open an issue in episodes on how a harness records its own use of
  a skill.

## 6. Verify

- [x] 6.1 A worked example skill passes Agent Skills validation unchanged.
- [x] 6.2 No MUST or SHALL about particulars or episodes objects outside
  informative sections.
- [x] 6.3 `openspec validate draft-technes-profile --strict`.
