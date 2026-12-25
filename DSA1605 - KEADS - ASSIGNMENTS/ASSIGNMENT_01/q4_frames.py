"""Q4 - Library frames with inheritance and default override."""
FRAMES = {
    "Member":     {"slots": {"name": None, "member_id": None, "max_books": 3, "loan_days": 14}},
    "Student":    {"is_a": "Member", "slots": {}},
    "Faculty":    {"is_a": "Member", "slots": {"max_books": 10, "loan_days": 30}},
    "Book":       {"slots": {"title": None}},
    "Textbook":   {"is_a": "Book", "slots": {"can_lend": True}},
    "Reference":  {"is_a": "Book", "slots": {"can_lend": False}},
    "Anil":       {"is_a": "Student", "slots": {"name": "Anil", "member_id": "S101", "borrowed": "IntroAI"}},
    "DrRao":      {"is_a": "Faculty", "slots": {"name": "Dr. Rao", "member_id": "F007"}},
    "IntroAI":    {"is_a": "Textbook", "slots": {"title": "Introduction to AI"}},
    "Britannica": {"is_a": "Reference", "slots": {"title": "Britannica"}},
}
def get(frame, slot):
    node = frame
    while node:
        if slot in FRAMES[node]["slots"]:
            return FRAMES[node]["slots"][slot], node
        node = FRAMES[node].get("is_a")
    return None, None

for q, f, s in [("How many books can Anil borrow?", "Anil", "max_books"),
                ("What is Dr. Rao's loan period (days)?", "DrRao", "loan_days"),
                ("Can Anil borrow Britannica?", "Britannica", "can_lend"),
                ("Can Introduction to AI be lent?", "IntroAI", "can_lend")]:
    value, source = get(f, s)
    print(f"Q: {q}\n   A: {value}   (inherited from frame '{source}')")
