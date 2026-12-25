"""Q1 - Hospital triage: production rules + patient frame.
Thresholds are illustrative for this assignment, not clinical guidance."""
FRAME_DEFAULTS = {"chest_pain": False, "systolic_bp": 120, "temp_c": 36.8, "age": 30}

RULES = [
    ("T1", "Critical", "chest_pain AND age > 50",   lambda p: p["chest_pain"] and p["age"] > 50),
    ("T2", "Critical", "systolic_bp < 90",          lambda p: p["systolic_bp"] < 90),
    ("T3", "Urgent",   "temp_c >= 39.0",            lambda p: p["temp_c"] >= 39.0),
    ("T4", "Urgent",   "chest_pain",                lambda p: p["chest_pain"]),
    ("T5", "Urgent",   "systolic_bp >= 180",        lambda p: p["systolic_bp"] >= 180),
    ("T6", "Routine",  "no other rule matched",     lambda p: True),
]

def triage(patient):
    p = {**FRAME_DEFAULTS, **patient}          # frame: defaults + patient slots
    for rid, level, cond, test in RULES:       # first match wins (most severe first)
        if test(p):
            return rid, level, cond

PATIENTS = {
    "P1 Kavin":  {"age": 62, "chest_pain": True,  "systolic_bp": 138},
    "P2 Meena":  {"age": 27, "temp_c": 39.4},
    "P3 Joseph": {"age": 45, "systolic_bp": 84},
    "P4 Farida": {"age": 34, "chest_pain": True},
    "P5 Arun":   {"age": 22},
}
print("TRIAGE RESULTS")
for name, data in PATIENTS.items():
    rid, level, cond = triage(data)
    print(f"{name:10s} {str(data):52s}\n           -> {level:8s} by {rid}: {cond}")
