#!/usr/bin/env python3
"""Write the plain-language confirmation of a contribution: every record as one sentence, with the questions that
the contributor has to answer before release. The text is meant to be pasted into the reply e-mail, so it uses no
schema terms (no field names, no ids except a short line number the contributor can refer to).

  python3 confirmation_card.py records.jsonl [--name "James"] [--out card.txt]

Standard library only. Reads ORCHID records (one JSON object per line) as written by the intake.
"""
import argparse
import json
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


def sentence(r):
    prop = r.get("property")
    what = PROPERTY.get(prop, (prop or "value").lower().replace("_", " "))
    phases = [phase_name(p) for p in r.get("phases") or []]
    at = conditions(r)
    ev = EVIDENCE.get(r.get("evidence_class"), r.get("evidence_class") or "of unstated origin")
    method = f", {r['method']}" if r.get("method") else ""
    tail = f" ({ev}{method}; {source(r)})"
    if prop == "PHASE_COMPOSITION":
        pcs = r.get("phase_compositions") or []
        desc = "; ".join(f"{pc.get('phase')} has {comp(pc.get('composition'))}" for pc in pcs) or "no composition given"
        if len(phases) > 1:
            return f"At {at}, {' and '.join(phases)} are in equilibrium, and {desc}.{tail}"
        return f"At {at}, {phases[0] if phases else 'the phase'} has the limiting composition {comp((pcs or [{}])[0].get('composition'))}.{tail}"
    if prop == "PHASE_ASSEMBLAGE":
        c = comp(r.get("overall_composition"))
        return f"At {at}{', for ' + c if c else ''}, the phases present are {', '.join(phases) or 'not given'}.{tail}"
    if prop in ("INVARIANT_TEMPERATURE", "TRANSITION_TEMPERATURE"):
        rx = (r.get("reaction") or {}).get("printed") or " + ".join(phases)
        return f"The {what} ({rx}) is {num(r.get('value'))}{uncertainty(r)} {r.get('unit', '')}.{tail}"
    c = comp(r.get("overall_composition"))
    ref = r.get("reference_state") or {}
    refs = ", ".join(f"{el.title()} as {v.get('phase')}" for el, v in sorted(ref.items()) if isinstance(v, dict))
    s = f"The {what} of {' + '.join(phases) or 'the alloy'}"
    s += f" ({c})" if c else ""
    s += f" at {at}" if at else ""
    s += f", relative to {refs}," if refs else ""
    s += f" is {num(r.get('value'))}{uncertainty(r)} {r.get('unit', '')}."
    return s + tail


def questions(r):
    q = []
    f = r.get("flags") or {}
    if r.get("temperature_K") is None:
        q.append("At what temperature was this measured or calculated?")
    if r.get("uncertainty") in (None, {}) and r.get("property") not in ("PHASE_ASSEMBLAGE",):
        q.append("Do you know its uncertainty? If not, we will record it as not stated.")
    note = json.dumps(r.get("origin") or {})
    if "AI inference" in note or "inferred" in note.lower():
        q.append("We had to infer which phase this refers to (shown above); is that right?")
    if r.get("pressure_Pa") is None:
        q.append("At what pressure? If it was ambient, we will record 1 atm.")
    if r.get("observation_type") == "equilibrium_property" and not r.get("overall_composition") and not r.get("phase_compositions"):
        q.append("What was the composition?")
    if r.get("property", "").endswith(("_FORM", "_MIX")) and not r.get("reference_state"):
        q.append("Relative to which states of the pure elements is this value given?")
    return q


def card(records, name=None):
    out = [f"Dear {name}," if name else "Hello,", "",
           "Thank you for your contribution. Below is how we read it, one line per value. Please check each line and",
           "reply with \"all correct\" or with the line numbers that need a change. Lines marked with a question need an",
           "answer before they can be released.", ""]
    qs = [questions(r) for r in records]
    count = {}
    for ql in qs:
        for q in ql:
            count[q] = count.get(q, 0) + 1
    common = [q for q, n in count.items() if n > COMMON]
    if common:
        out += ["Questions that apply to many lines:"]
        out += [f"- {q} (lines: {', '.join(str(i) for i, ql in enumerate(qs, 1) if q in ql) if count[q] < len(records) else 'all'})"
                for q in common]
        out.append("")
    open_q = len(common)
    for i, (r, ql) in enumerate(zip(records, qs), 1):
        out.append(f"{i}. {sentence(r)}")
        for q in ql:
            if q not in common:
                out.append(f"   Question: {q}")
                open_q += 1
    out += ["", f"{len(records)} values; {open_q} questions.",
            "Nothing is released until you have answered. You will be credited by name in the release."]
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
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
