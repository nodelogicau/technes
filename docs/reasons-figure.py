#!/usr/bin/env python3
"""Redraw the proof figure in docs/index.html from the technes binary's own
output on docs/example.

    python3 docs/reasons-figure.py

Runs `technes show search-web --history --json` and `technes stale --json`
on the example's technes workspace, with --claims set to the example's claims,
and rewrites the SVG between the REASONS-FIGURE markers in index.html.
Nothing outside the markers is touched. With the same binary the result is
byte-identical; with a newer one the version written into the figure changes,
which is the signal to re-read the caption.

The version is on the left, its reasons on the right: each claim it rests on,
marked as withdrawn or as still holding in words, and what it was drawn from.
Below, the acts about the version in order, each saying whose it was, and the
withdrawal after them. Ids and digests are never drawn. The times are those
in the committed example, so they don't change from one run to the next.
"""

import datetime as dt
import json
import os
import subprocess
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
PRACTICE = os.path.join(HERE, "example", "practice")
KNOWLEDGE = os.path.join(HERE, "example", "knowledge")
PAGE = os.path.join(HERE, "index.html")
SKILL = "search-web"
BEGIN = "<!-- REASONS-FIGURE:BEGIN -->"
END = "<!-- REASONS-FIGURE:END -->"

WIDTH = 820
REASON_X = 320
REASON_W = 480
CHARS = 64       # characters per line at the small size in a reason box
SLOT_W = 180     # one act, or the withdrawal
SLOT_GAP = 20
ACT_H = 74


def run(*args, claims=True):
    cmd = ["technes", "--workspace", PRACTICE, *args, "--json"]
    if claims:
        cmd += ["--claims", KNOWLEDGE]
    out = subprocess.run(cmd, check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def when(stamp):
    return dt.datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ")


def hhmm(stamp):
    return when(stamp).strftime("%H:%M UTC")


def name(ref):
    """The last segment of a person's URL, as a name: https://example.com/ada is Ada."""
    return ref.rstrip("/").rsplit("/", 1)[-1].capitalize()


def wrap(text, width=CHARS):
    out, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + (1 if cur else 0) <= width:
            cur = f"{cur} {w}" if cur else w
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def whose(by, person):
    """Who an act was by, in words."""
    author, harness = by.get("author"), by.get("harness")
    if harness:
        return f"{harness}" + (f", for {name(author)}" if author else "")
    if author == person:
        return f"{name(author)}, by hand"
    return name(author) if author else "nobody named"


def main():
    version = run("version", claims=False)["version"]
    shown = run("show", SKILL, "--history")
    stale = next((s for s in run("stale")["stale"]
                  if s["skill"] == shown["skill"]), None)
    person = shown["person"]
    withdrawn = {w["ref"]: w for w in (stale or {}).get("withdrawn", [])}
    reasons = shown["reasons"]
    acts = [a for a in shown["history"]["acts"] if a["valid"] and not a["other_files"]]
    skill_name = shown["skill"].split("/")[0]

    svg = []
    add = svg.append

    # Reasons, laid out first so the version's box can match their height.
    y = 50
    reason_boxes = []  # (y, h, lines, cls, tip)
    for r in reasons:
        w = withdrawn.get(r["ref"])
        lines = []
        if w:
            lines.append(("stale-t", f'withdrawn · {hhmm(w["withdrawal"]["at"])}'))
        elif r["status"] == "stands":
            lines.append(("strong", "still holds"))
        else:
            lines.append(("strong", r["status"]))
        for line in wrap(r.get("statement", "")):
            lines.append(("", line))
        if w:
            for i, line in enumerate(wrap("why: " + w["withdrawal"]["reason"])):
                lines.append(("lbl", line))
        tip = [r["status"], f'recorded by {whose(r["recorded_by"], None)}',
               f'at {r["recorded_at"]}']
        if w:
            tip += [f'withdrawn by {whose(w["withdrawal"]["by"], None)}',
                    f'at {w["withdrawal"]["at"]}']
        h = 22 + 18 * len(lines)
        reason_boxes.append((y, h, lines, "box-stale" if w else "box", tip))
        y += h + 16
    drawn = shown["drawn_from"]
    drawn_y = y
    drawn_h = 26 + 18 * len(drawn)
    reasons_bottom = drawn_y + drawn_h

    acts_top = reasons_bottom + 66
    height = acts_top + ACT_H + 56

    add(f'<svg class="min720" viewBox="0 0 {WIDTH} {height}" role="img" '
        f'aria-labelledby="proof-title proof-desc">')
    add(f'  <title id="proof-title">{escape(skill_name)}, as the binary shows it</title>')
    add('  <desc id="proof-desc">On the left, version 1 of the skill, with its '
        'standing. On the right, the claims it rests on, each marked in words as '
        'withdrawn or as still holding, with the reason given for a withdrawal, and the '
        'record it was drawn from. Below, the acts about the version in order, each '
        'saying whose it was, and then the withdrawal, after which the standing is '
        'unchanged.</desc>')
    add('  <defs>')
    add('    <marker id="ahp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" '
        'class="head"/></marker>')
    add('  </defs>')
    add('  <text x="120" y="30" text-anchor="middle" class="lbl" font-weight="600">the version</text>')
    add(f'  <text x="{REASON_X + REASON_W / 2:.0f}" y="30" text-anchor="middle" class="lbl" '
        f'font-weight="600">its reasons</text>')

    # The version.
    sx, sy, sw, sh = 20, 50, 200, reasons_bottom - 50
    counts = (stale or {}).get("reasons")
    add(f'  <g><title>{escape(shown["skill"])} · profile {escape(shown["profile"])} · '
        f'standing: {escape(shown["standing"])} · stale: {str(shown["stale"]).lower()}</title>')
    add(f'    <rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="12" class="box-accent"/>')
    add(f'    <text x="{sx + 20}" y="{sy + 32}" font-weight="600">{escape(skill_name)}</text>')
    add(f'    <text x="{sx + 20}" y="{sy + 54}" class="small lbl">version {shown["version"]}</text>')
    add(f'    <text x="{sx + 20}" y="{sy + 84}" class="accent-t">{escape(shown["standing"])}</text>')
    if counts:
        add(f'    <text x="{sx + 20}" y="{sy + 112}" class="stale-t small">'
            f'{counts["withdrawn"]} of {counts["total"]} reasons withdrawn</text>')
        add(f'    <text x="{sx + 20}" y="{sy + 132}" class="small lbl">reported to '
            f'{escape(name(stale["to_be_decided_by"]))},</text>')
        add(f'    <text x="{sx + 20}" y="{sy + 150}" class="small lbl">standing unchanged</text>')
    add('  </g>')

    # Its reasons.
    for (ry, rh, lines, cls, tip) in reason_boxes:
        add(f'  <g><title>{escape(" · ".join(tip))}</title>')
        add(f'    <rect x="{REASON_X}" y="{ry}" width="{REASON_W}" height="{rh}" rx="10" class="{cls}"/>')
        for i, (lc, text) in enumerate(lines):
            attrs = ' font-weight="600"' if lc == "strong" else ""
            cls_attr = "small" + (f" {lc}" if lc and lc != "strong" else "")
            add(f'    <text x="{REASON_X + 16}" y="{ry + 24 + i * 18}" class="{cls_attr}"{attrs}>'
                f'{escape(text)}</text>')
        add('  </g>')
        add(f'  <path d="M{sx + sw},{ry + rh / 2:.0f} L{REASON_X - 4},{ry + rh / 2:.0f}" '
            f'class="edge" marker-end="url(#ahp)"/>')
    first_y = reason_boxes[0][0] + reason_boxes[0][1] / 2
    add(f'  <text x="{(sx + sw + REASON_X) / 2:.0f}" y="{first_y - 8:.0f}" text-anchor="middle" '
        f'class="lbl small">rests on</text>')

    add(f'  <g><title>{escape(" · ".join(d["status"] + ": " + d.get("why", "") for d in drawn))}</title>')
    add(f'    <rect x="{REASON_X}" y="{drawn_y}" width="{REASON_W}" height="{drawn_h}" rx="10" class="trace"/>')
    add(f'    <text x="{REASON_X + 16}" y="{drawn_y + 22}" class="small" font-weight="600">'
        f'drawn from · not looked up</text>')
    for i, d in enumerate(drawn):
        add(f'    <text x="{REASON_X + 16}" y="{drawn_y + 40 + i * 18}" class="small lbl">'
            f'{escape(d["ref"])}</text>')
    add('  </g>')
    add(f'  <path d="M{sx + sw},{drawn_y + drawn_h / 2:.0f} L{REASON_X - 4},{drawn_y + drawn_h / 2:.0f}" '
        f'class="edge edge-dash" marker-end="url(#ahp)"/>')
    add(f'  <text x="{(sx + sw + REASON_X) / 2:.0f}" y="{drawn_y + drawn_h / 2 - 8:.0f}" '
        f'text-anchor="middle" class="lbl small">drawn from</text>')

    # The acts, then the withdrawal.
    day = when(acts[0]["at"]).strftime("%-d %B %Y")
    add(f'  <line x1="20" y1="{acts_top - 40}" x2="{WIDTH - 20}" y2="{acts_top - 40}" class="divider"/>')
    add(f'  <text x="20" y="{acts_top - 12}" class="lbl" font-weight="600">who decided · {escape(day)}</text>')
    slots = []
    for a in acts:
        label = {"trial": "on trial"}.get(a["standing"], a["standing"])
        cls = "box-accent" if a["decision"] else "box"
        lines = [("strong", label), ("small", hhmm(a["at"])),
                 ("accent-t small" if a["decision"] else "small lbl", whose(a["by"], person))]
        tip = [a["standing"], f'by {whose(a["by"], person)}', f'at {a["at"]}',
               "a decision" if a["decision"] else "not a decision"]
        slots.append((cls, lines, tip))
    for w in withdrawn.values():
        lines = [("stale-t", "a reason withdrawn"), ("small", hhmm(w["withdrawal"]["at"])),
                 ("small lbl", "standing unchanged")]
        tip = [f'withdrawn by {whose(w["withdrawal"]["by"], None)}', f'at {w["withdrawal"]["at"]}']
        slots.append(("box-stale", lines, tip))
    for i, (cls, lines, tip) in enumerate(slots):
        x = 20 + i * (SLOT_W + SLOT_GAP)
        add(f'  <g><title>{escape(" · ".join(tip))}</title>')
        add(f'    <rect x="{x}" y="{acts_top}" width="{SLOT_W}" height="{ACT_H}" rx="8" class="{cls}"/>')
        for j, (lc, text) in enumerate(lines):
            if lc == "strong":
                add(f'    <text x="{x + 12}" y="{acts_top + 22}" font-weight="600">{escape(text)}</text>')
            elif lc == "stale-t":
                add(f'    <text x="{x + 12}" y="{acts_top + 22}" class="stale-t">{escape(text)}</text>')
            else:
                add(f'    <text x="{x + 12}" y="{acts_top + 22 + j * 20}" class="{lc}">{escape(text)}</text>')
        add('  </g>')
        if i:
            add(f'  <path d="M{x - SLOT_GAP},{acts_top + ACT_H / 2:.0f} L{x - 3},{acts_top + ACT_H / 2:.0f}" '
                f'class="edge" marker-end="url(#ahp)"/>')

    add(f'  <text x="{WIDTH - 20}" y="{height - 14}" text-anchor="end" class="small lbl">'
        f'{len(reasons)} reasons · {len(acts)} acts · drawn by technes {escape(version)}</text>')
    add('</svg>')

    page = open(PAGE, encoding="utf-8").read()
    i, j = page.find(BEGIN), page.find(END)
    if i < 0 or j < i:
        sys.exit(f"{PAGE}: REASONS-FIGURE markers not found")
    new = page[: i + len(BEGIN)] + "\n" + "\n".join(svg) + "\n" + page[j:]
    if new != page:
        with open(PAGE, "w", encoding="utf-8") as f:
            f.write(new)
    print(f"reasons figure: {len(reasons)} reasons, {len(withdrawn)} withdrawn, "
          f"{len(acts)} acts, technes {version}")


if __name__ == "__main__":
    main()
