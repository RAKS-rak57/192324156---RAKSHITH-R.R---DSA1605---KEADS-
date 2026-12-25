"""Q7 - IT help-desk knowledge base: baseline keyword search vs concept-tagged search."""
import re, math, csv

# id: (title, body, status)  -- status is used only by the revised system
KB = {
 "A1": ("Wifi password old", "wifi password for the campus network is shared at the library desk 2022", "outdated"),
 "A2": ("Connect to campus Wi-Fi", "join the campus network using your student id and portal password", "current"),
 "A3": ("Reset portal password", "forgot password reset it from the login page with otp", "current"),
 "A4": ("Password change (copy)", "how to change password visit the lab and ask staff", "duplicate"),
 "A5": ("VPN setup", "install vpn client and sign in with student id for off campus access", "current"),
 "A6": ("Printing in the library", "send file to print queue and collect using id card", "current"),
 "A7": ("Install licensed software", "download matlab and office from the software centre", "current"),
 "A8": ("Exam portal login", "open exam portal in chrome clear cache if the page does not load", "current"),
}
# knowledge captured from support staff (was only "in their heads")
NEW = {"A9": ("Account locked", "account locks after five wrong attempts wait 15 minutes or visit the help desk", "current")}

CONCEPTS = {
 "wifi": ["wifi", "wi-fi", "internet", "wireless", "network"],
 "password": ["password", "passcode", "pwd", "forgot", "reset"],
 "vpn": ["vpn", "home", "remote", "off campus", "outside"],
 "print": ["print", "printing", "printer", "printout", "xerox"],
 "software": ["software", "matlab", "office", "install", "licence"],
 "exam": ["exam", "test", "assessment", "quiz"],
 "locked": ["locked", "blocked", "attempts", "disabled"],
}
# (query, expected article or None = should escalate to staff)
TESTS = [
 ("wifi password", "A2"), ("internet not working in hostel", "A2"), ("forgot my pwd", "A3"),
 ("how to change password", "A3"), ("access library journals from home", "A5"),
 ("take a printout", "A6"), ("matlab licence", "A7"), ("test website not opening", "A8"),
 ("my account is blocked", "A9"), ("vpn not connecting", "A5"),
 ("printer in library", "A6"), ("projector not working", None),
]
tok = lambda s: re.findall(r"[a-z0-9]+", s.lower().replace("wi-fi", "wifi"))

def baseline(q):
    scores = {k: len(set(tok(q)) & set(tok(t + " " + b))) for k, (t, b, _) in KB.items()}
    best = max(scores, key=scores.get)          # ties: first article
    return best if scores[best] else None

def concepts(text):
    low = " " + " ".join(tok(text)) + " "
    return {c for c, words in CONCEPTS.items()
            if any(" " + " ".join(tok(w)) + " " in low for w in words)}

LIVE = {k: v for k, v in {**KB, **NEW}.items() if v[2] == "current"}
TAGS = {k: concepts(t) for k, (t, _, _) in LIVE.items()}   # tags from titles
TAGS["A2"] = {"wifi"}

def revised(q):
    qc, qw = concepts(q), set(tok(q))
    def score(k):
        t, b, _ = LIVE[k]
        union = qc | TAGS[k]
        jac = len(qc & TAGS[k]) / len(union) if union else 0
        overlap = len(qw & set(tok(t + " " + b))) / len(qw)
        return 0.7 * jac + 0.3 * overlap
    best = max(LIVE, key=score)
    return best if score(best) >= 0.30 else None     # below threshold: escalate

rows, totals = [], [0, 0]
print(f"{'Query':34s}{'Expect':8s}{'Base':10s}{'Revised':10s}")
for q, exp in TESTS:
    b, r = baseline(q), revised(q)
    totals[0] += b == exp; totals[1] += r == exp
    f = lambda x: x or "none"
    mark = lambda x: f(x) + (" ok" if x == exp else " X")
    print(f"{q:34s}{f(exp):8s}{mark(b):10s}{mark(r):10s}")
    rows.append([q, f(exp), mark(b), mark(r)])
n = len(TESTS)
print(f"\nTop-1 accuracy  baseline: {totals[0]}/{n} = {totals[0]/n:.1%}   revised: {totals[1]}/{n} = {totals[1]/n:.1%}")
with open("q7_results.csv", "w", newline="") as fh:
    csv.writer(fh).writerows([["query", "expected", "baseline", "revised"]] + rows)

# Held-out queries: added after the revised method was frozen (no tuning afterwards)
HELD = [("cannot connect to wireless", "A2"), ("reset my passcode", "A3"), ("how do I print my record", "A6"),
        ("need office software", "A7"), ("quiz page is blank", "A8"), ("login disabled after many tries", "A9"),
        ("remote access to college server", "A5"), ("email id not created", None)]
print("\nHELD-OUT QUERIES")
h = [0, 0]
for q, exp in HELD:
    b, r = baseline(q), revised(q)
    h[0] += b == exp; h[1] += r == exp
    print(f"{q:34s}{exp or 'none':8s}{(b or 'none') + (' ok' if b == exp else ' X'):10s}{(r or 'none') + (' ok' if r == exp else ' X')}")
print(f"Held-out accuracy  baseline: {h[0]}/{len(HELD)}   revised: {h[1]}/{len(HELD)}")

# Stress queries: typos, spacing and uncovered problems, to expose remaining errors
STRESS = [("wi fi keeps dropping", "A2"), ("pasword not wrking", "A3"),
          ("printer paper jam", None), ("password for exam portal", "A8")]
print("\nSTRESS QUERIES (revised system)")
s = 0
for q, exp in STRESS:
    r = revised(q); s += r == exp
    print(f"{q:34s}expected {exp or 'none':6s}got {r or 'none':6s}{'ok' if r == exp else 'X'}")
print(f"Stress accuracy: {s}/{len(STRESS)}")
