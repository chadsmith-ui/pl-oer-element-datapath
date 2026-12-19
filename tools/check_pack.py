#!/usr/bin/env python3
"""Check a diagram pack before using it:   python3 check_pack.py path/to/pack-folder   (needs lxml)
Lists the wires, groups, box places and anything the sanitizer would drop."""
import importlib.util, json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
ctl = next((p for p in (os.path.join(here, "..", "elements", "pl-datapath", "pl-datapath.py"),
                        os.path.join(here, "..", "out", "elements", "pl-datapath", "pl-datapath.py")) if os.path.isfile(p)), None)
if not ctl or len(sys.argv) != 2:
    sys.exit("usage: check_pack.py <pack folder containing diagram.svg [and pack.json]>")
spec = importlib.util.spec_from_file_location("pld", ctl); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
folder = sys.argv[1]
svgp, jp = os.path.join(folder, "diagram.svg"), os.path.join(folder, "pack.json")
raw = open(svgp, "rb").read()
try:
    pk = m.Pack(os.path.basename(os.path.abspath(folder)), raw, json.load(open(jp)) if os.path.isfile(jp) else {})
except ValueError as e:
    sys.exit("PROBLEM: %s" % e)
print("OK: %d wires, %d groups, %d junctions, viewBox %s" % (len(pk.ids), len([g for g in pk.members.values() if len(g) > 1]), len(pk.junc), pk.vb))
for w in pk.wires:
    g = pk.group_of[w["id"]]
    print("  %-28s %s%s%s" % (w["id"], "arrowhead  " if w["head"] else "           ", "chevrons:%d  " % len(w["chev"]) if w["chev"] else "", "" if g == w["id"] else "(in group %s)" % g))
dropped = sorted({t for t in re.findall(rb"<\s*(script|style|foreignObject|image|a|switch|filter|mask|pattern)\b", raw)})
if dropped:
    print("NOTE: these elements are ignored for safety:", ", ".join(d.decode() for d in dropped))
print("presets:", len(pk.presets), " controls:", len(pk.controls))
