#!/usr/bin/env python3
"""Write the plain-language confirmation of a contribution: every record as one sentence, with the questions that
the contributor has to answer before release. The text is meant to be pasted into the reply e-mail, so it uses no
schema terms (no field names, no ids except a short line number the contributor can refer to).

  python3 confirmation_card.py records.jsonl [--name "James"] [--out card.txt]

Standard library only. Reads ORCHID records (one JSON object per line) as written by the intake.
"""
import argparse
import json
import re
import sys

PROPERTY = {
    "HM_FORM": "enthalpy of formation", "HM_MIX": "enthalpy of mixing", "SM_FORM": "entropy of formation",
    "SM": "entropy", "CPM": "heat capacity", "GM_FORM": "Gibbs energy of formation", "ACR": "activity",
    "MU": "chemical potential", "INVARIANT_TEMPERATURE": "temperature of the invariant reaction",
    "TRANSITION_TEMPERATURE": "transition temperature", "LATTICE_A": "lattice parameter a",
    "LATTICE_C": "lattice parameter c", "PHASE_COMPOSITION": "composition", "PHASE_ASSEMBLAGE": "phases present",
}
COMMON = 5  # a question asked of more than this many lines is asked once, at the top
EVIDENCE = {"experimental": "measured", "dft": "calculated (DFT)", "model": "calculated (model)",
            "unspecified": "of unstated origin"}


def num(x):
    return f"{x:g}" if isinstance(x, (int, float)) else str(x)


def comp(c):
    if not c:
        return ""
    return ", ".join(f"x({el.title()}) = {num(v)}" for el, v in sorted(c.items()))


def phase_name(p):
    label, model = p.get("label"), p.get("model_phase")
    if label and model and label.upper() != model.upper():
        return f"{label} (CALPHAD phase name {model})"
    return label or model or "an unnamed phase"


def conditions(r):
    parts = []
    if r.get("temperature_K") is not None:
        parts.append(f"{num(r['temperature_K'])} K")
    p = r.get("pressure_Pa")
    if p is not None:
        parts.append("1 atm" if abs(p - 101325) < 1 else ("1 bar" if abs(p - 1e5) < 1 else f"{num(p)} Pa"))
    return " and ".join(parts)


def uncertainty(r):
    u = r.get("uncertainty")
    if isinstance(u, dict) and u.get("value") is not None:
        return f" ± {num(u['value'])}"
    return ""


def source(r):
    loc = r.get("locator") or {}
    bits = [b for b in (loc.get("label"), f"p. {loc['page']}" if loc.get("page") else None) if b]
    where = ", ".join(bits)
    row = loc.get("row")
    if row is not None:
        where = f"{where}; row {row} of your file" if where else f"row {row} of your file"
    return where or "your file"


SHORT = {"HM_FORM": "\u0394Hf", "HM_MIX": "\u0394Hmix", "SM_FORM": "\u0394Sf", "SM": "S", "CPM": "Cp",
         "GM_FORM": "\u0394Gf", "ACR": "activity", "MU": "\u03bc", "LATTICE_A": "a", "LATTICE_C": "c"}


def short_comp(c):
    """x of every element but the first (alphabetical): one number for a binary."""
    if not c:
        return ""
    els = sorted(c)
    return ", ".join(f"x({el.title()}) = {num(c[el])}" for el in (els[1:] if len(els) > 1 else els))


def where(r):
    loc = r.get("locator") or {}
    label = re.split(r" \(|;", str(loc.get("label") or ""))[0].strip()
    bits = [b for b in (label, f"p. {loc['page']}" if loc.get("page") else None) if b]
    return ", ".join(bits)


def their_value(r):
    """The value as the contributor wrote it; our conversion is not shown."""
    vp, up = r.get("value_printed"), r.get("unit_printed")
    if vp not in (None, ""):
        vp = str(vp).replace("+-", "\u00b1")
        unit = up or ""
        if unit and (unit in vp or (unit.lower().replace("\u00b0", "").replace("deg", "") in ("c", "k") and re.search(r"[CK]", vp))):
            unit = ""
        return f"{vp} {unit}".strip()
    return f"{num(r.get('value'))}{uncertainty(r)} {r.get('unit', '')}".strip()


def temp(r):
    t = r.get("temperature_K")
    return f"{round(t):d} K" if isinstance(t, (int, float)) else "T not given"


def sentence(r):
    prop = r.get("property")
    labels = [p.get("label") or p.get("model_phase") or "?" for p in r.get("phases") or []]
    T = temp(r)
    p = r.get("pressure_Pa")
    if p is not None and abs(p - 101325) > 1 and abs(p - 1e5) > 1:
        T += f", {num(p)} Pa"
    ref = f" ({where(r)})" if where(r) else ""
    if prop == "PHASE_COMPOSITION":
        pcs = r.get("phase_compositions") or []
        desc = "; ".join(f"{pc.get('phase')} at {short_comp(pc.get('composition'))}" for pc in pcs)
        if len(labels) == 1:
            return f"{T}: {labels[0]} limit at {short_comp((pcs or [{}])[0].get('composition'))}{ref}"
        return f"{T}, {' + '.join(labels)}: {desc}{ref}"
    if prop == "PHASE_ASSEMBLAGE":
        return f"{T}, {short_comp(r.get('overall_composition'))}: {' + '.join(labels)}{ref}"
    if prop in ("INVARIANT_TEMPERATURE", "TRANSITION_TEMPERATURE"):
        rx = (r.get("reaction") or {}).get("printed") or " + ".join(labels)
        return f"{rx}: {their_value(r)}{ref}"
    what = SHORT.get(prop, PROPERTY.get(prop, (prop or "value").lower().replace("_", " ")))
    who = " + ".join(labels) or short_comp(r.get("overall_composition")) or "alloy"
    if not labels and r.get("overall_composition"):
        who = short_comp(r.get("overall_composition"))
    return f"{who}, {T}: {what} = {their_value(r)}{ref}"


CAP = 8  # longer lists go to the attached file


def capped(items):
    items = sorted(items)
    if len(items) <= CAP:
        return ", ".join(items)
    return ", ".join(items[:CAP]) + f" and {len(items) - CAP} more (attached list)"


def assumptions(records):
    """What we assumed for all lines, to be checked once: pressure, element reference states, phase names."""
    out = []
    if all(abs((r.get("pressure_Pa") or 0) - 101325) < 1 for r in records):
        out.append("Pressure 1 atm throughout.")
    refs = {}
    for r in records:
        for el, v in (r.get("reference_state") or {}).items():
            if isinstance(v, dict) and v.get("phase"):
                refs.setdefault(el.title(), set()).add(v["phase"])
    if refs:
        out.append("Reference states of the elements: " + capped(f"{el} {'/'.join(sorted(ph)) if len(ph) < 3 else 'stable form at each temperature'}" for el, ph in refs.items()) + ".")
    names = {}
    for r in records:
        for p in r.get("phases") or []:
            if p.get("label") and p.get("model_phase") and p["label"].upper() != p["model_phase"].upper():
                names.setdefault(p["label"], p["model_phase"])
    if names:
        out.append("Phase names in CALPHAD databases: " + capped(f"{k} = {v}" for k, v in names.items()) + ".")
    return out


def questions(r):
    q = []
    f = r.get("flags") or {}
    if r.get("temperature_K") is None:
        q.append("Temperature?")
    if r.get("uncertainty") in (None, {}) and r.get("property") not in ("PHASE_ASSEMBLAGE",):
        q.append("Uncertainty?")
    note = json.dumps(r.get("origin") or {})
    if "AI inference" in note or "inferred" in note.lower():
        q.append("Phase correct?")
    if r.get("pressure_Pa") is None:
        q.append("Pressure?")
    if r.get("observation_type") == "equilibrium_property" and not r.get("overall_composition") and not r.get("phase_compositions"):
        q.append("Composition?")
    if r.get("property", "").endswith(("_FORM", "_MIX")) and not r.get("reference_state"):
        q.append("Reference states of the elements?")
    return q


def ranges(nums):
    out, start = [], None
    for i, n in enumerate(nums):
        if start is None:
            start = n
        if i + 1 == len(nums) or nums[i + 1] != n + 1:
            out.append(str(start) if start == n else f"{start}\u2013{n}")
            start = None
    return ", ".join(out)


def system_name(r):
    return "\u2013".join(e.title() for e in sorted(r.get("elements") or str(r.get("chemical_system", "")).split("-")) if e) or "other"


def source_name(r):
    paper = str(r.get("paper") or "")
    if paper.startswith("doi:"):
        return paper
    return where(r).split(",")[0] or "your file"


def card(records, name=None):
    # group by system, then by source (DOI, or the table of the contributor's file); numbering follows the groups
    order = sorted(range(len(records)), key=lambda i: (system_name(records[i]), source_name(records[i]), i))
    records = [records[i] for i in order]
    out = [f"Dear {name}," if name else "Hello,", "",
           "Thank you. This is how we read your data, one line per value. Please reply \"all correct\" or give the",
           "line numbers to change, and answer the questions if you can.", ""]
    asm = assumptions(records)
    if asm:
        out += ["We assumed (please check):"] + [f"- {x}" for x in asm] + [""]
    qs = [questions(r) for r in records]
    count = {}
    for ql in qs:
        for q in ql:
            count[q] = count.get(q, 0) + 1
    common = [q for q, n in count.items() if n > COMMON]
    if common:
        out += ["Questions:"]
        out += [(f"- {q} (lines {ranges([i for i, ql in enumerate(qs, 1) if q in ql])})" if count[q] < len(records) else f"- {q} (all lines)")
                for q in common]
        out.append("")
    open_q = len(common)
    head = (None, None)
    for i, (r, ql) in enumerate(zip(records, qs), 1):
        sysn, src = system_name(r), source_name(r)
        if sysn != head[0]:
            out += ["", sysn, "=" * len(sysn)]
        if (sysn, src) != head:
            out += ["", f"From {src}:"]
        head = (sysn, src)
        out.append(f"{i}. {sentence(r)}")
        for q in ql:
            if q not in common:
                out.append(f"   {q}")
                open_q += 1
    out += ["", "Nothing is released before you reply. You will be credited by name."]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("records")
    ap.add_argument("--name")
    ap.add_argument("--out")
    a = ap.parse_args()
    recs = [json.loads(l) for l in open(a.records) if l.strip()]
    text = card(recs, a.name)
    if a.out:
        open(a.out, "w").write(text)
        if "(attached list)" in text:
            global CAP
            CAP = 10 ** 9
            full = "Full lists of what we assumed:\n\n" + "\n\n".join(f"- {x}" for x in assumptions(recs)) + "\n"
            open(a.out.rsplit(".", 1)[0] + "-assumptions.txt", "w").write(full)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
