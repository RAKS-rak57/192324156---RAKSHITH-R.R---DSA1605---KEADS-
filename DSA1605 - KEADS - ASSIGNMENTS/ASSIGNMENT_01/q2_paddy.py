"""Q2 - Rules acquired from the plant pathologist, with certainty factors."""
def combine(a, b):
    return a + b * (1 - a)

def diagnose(f):
    out, trace = {}, []
    if f.get("brown_oval_grey_spots") and f.get("humid_days", 0) >= 3:
        out["blast"] = 0.60; trace.append("P1 fired: blast CF=0.60")
        if f.get("spots_on_lower_leaves"):
            out["blast"] = combine(out["blast"], 0.30); trace.append(f"P2 fired: blast CF={out['blast']:.2f}")
        if f.get("high_nitrogen"):
            out["blast"] = combine(out["blast"], 0.30); trace.append(f"P3 fired: blast CF={out['blast']:.2f}")
    if f.get("whole_leaf_yellow") and not f.get("spots"):
        out["nutrient_deficiency"] = 0.70; trace.append("P4 fired: nutrient deficiency CF=0.70")
        if not f.get("soil_test_done"):
            trace.append("P5 fired: ACTION = request a soil test")
    return out, trace or ["No rule fired: refer to an expert"]

CASES = {
    "Field A": {"brown_oval_grey_spots": True, "spots": True, "humid_days": 5,
                "spots_on_lower_leaves": True, "high_nitrogen": True},
    "Field B": {"whole_leaf_yellow": True, "spots": False},
    "Field C": {"brown_oval_grey_spots": True, "spots": True, "humid_days": 1},
}
for name, facts in CASES.items():
    result, trace = diagnose(facts)
    print(name)
    for line in trace: print("   ", line)
    print("    Conclusion:", {k: round(v, 3) for k, v in result.items()} or "none")
