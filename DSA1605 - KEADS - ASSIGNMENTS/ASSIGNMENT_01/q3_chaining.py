"""Q3 - Forward and backward chaining on the loan rule base."""
RULES = [
    ("R1", ["Salaried", "Income_Stable"], "Employment_Secure"),
    ("R2", ["Credit_Score_Good", "No_Defaults"], "Good_Credit"),
    ("R3", ["Employment_Secure", "Good_Credit"], "Low_Risk"),
    ("R4", ["Low_Risk", "Amount_Within_Limit"], "Approve_Loan"),
    ("R5", ["Self_Employed", "Income_Stable", "Has_Collateral"], "Employment_Secure"),
    ("R6", ["Low_Risk", "Amount_Exceeds_Limit"], "Refer_To_Manager"),
]
CASE_A = ["Salaried", "Income_Stable", "Credit_Score_Good", "No_Defaults", "Amount_Within_Limit"]
CASE_B = ["Self_Employed", "Income_Stable", "Has_Collateral", "Credit_Score_Good",
          "No_Defaults", "Amount_Exceeds_Limit"]

def forward(initial):
    wm, fired, step = list(initial), set(), 0
    while True:
        conflict = [r for r in RULES if r[0] not in fired
                    and all(c in wm for c in r[1]) and r[2] not in wm]
        if not conflict: return wm
        rid, _, head = conflict[0]                    # rule-order resolution
        step += 1; fired.add(rid); wm.append(head)
        print(f"  Step {step}: conflict set={[r[0] for r in conflict]} fire {rid} -> add {head}")

def backward(goal, facts, depth=0, asked=None):
    pad = "  " * (depth + 1)
    if goal in facts:
        print(f"{pad}{goal}: known fact [TRUE]"); return True
    rules = [r for r in RULES if r[2] == goal]
    if not rules:
        print(f"{pad}{goal}: not known, no rule concludes it -> ASK USER [unproved]")
        asked.append(goal); return False
    for rid, conds, _ in rules:
        print(f"{pad}{goal}: try {rid} (needs {', '.join(conds)})")
        if all(backward(c, facts, depth + 1, asked) for c in conds):
            print(f"{pad}{goal}: proved by {rid} [TRUE]"); return True
        print(f"{pad}{goal}: {rid} failed")
    return False

for name, case in (("A", CASE_A), ("B", CASE_B)):
    print(f"FORWARD CHAINING - Case {name}")
    final = forward(case)
    print("  Added:", final[len(case):])
    print("  Approve_Loan derived?", "Approve_Loan" in final, "\n")
    print(f"BACKWARD CHAINING - Case {name}, goal Approve_Loan")
    q = []
    print("  Result:", backward("Approve_Loan", case, asked=q), "| Would ask:", q, "\n")
