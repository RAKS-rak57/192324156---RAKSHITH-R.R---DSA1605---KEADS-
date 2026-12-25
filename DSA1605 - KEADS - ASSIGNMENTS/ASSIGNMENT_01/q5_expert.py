"""Q5 - Laptop fault diagnosis expert system with certainty factors."""
RULES = {
    "L1": (["no_power_led", "adapter_led_off"], "faulty_adapter", 0.80),
    "L2": (["no_power_led", "works_on_other_adapter"], "faulty_adapter", 0.60),
    "L3": (["no_power_led", "adapter_led_on"], "battery_or_board_fault", 0.60),
    "L4": (["hot_to_touch", "fan_noisy"], "cooling_blocked", 0.75),
    "L5": (["shuts_down_under_load", "hot_to_touch"], "cooling_blocked", 0.70),
    "L6": (["slow_boot", "disk_usage_100"], "failing_or_slow_disk", 0.70),
    "L7": (["slow_with_many_apps", "ram_usage_above_90"], "insufficient_ram", 0.85),
}
ADVICE = {"cooling_blocked": "Clean the vents and fan, replace thermal paste",
          "faulty_adapter": "Test with a known-good adapter and replace it",
          "battery_or_board_fault": "Test the battery, then inspect the board",
          "failing_or_slow_disk": "Run a SMART test, back up data, consider an SSD",
          "insufficient_ram": "Close start-up apps or add RAM"}

def infer(facts):
    cf, used = {}, {}
    for rid, (conds, goal, rule_cf) in RULES.items():
        if all(c in facts for c in conds):
            new = rule_cf * min(facts[c] for c in conds)
            old = cf.get(goal, 0)
            cf[goal] = old + new * (1 - old)
            used.setdefault(goal, []).append(rid)
            print(f"  {rid} fired: {goal}  CF={rule_cf}x{min(facts[c] for c in conds)}={new:.3f}"
                  f"  combined={cf[goal]:.3f}")
    return cf, used

facts = {"hot_to_touch": 0.9, "fan_noisy": 0.8, "shuts_down_under_load": 1.0}
print("Facts supplied:", facts)
cf, used = infer(facts)
best = max(cf, key=cf.get)
print(f"\nDiagnosis: {best} (CF {cf[best]:.3f})\nAdvice: {ADVICE[best]}")
print("\nUser: WHY do you ask whether the fan is noisy?")
print(f"System: To test rule L4. IF {' AND '.join(RULES['L4'][0])} THEN {RULES['L4'][1]}.")
print(f"\nUser: HOW did you conclude {best}?")
for r in used[best]:
    print(f"System: {r}: {' AND '.join(RULES[r][0])} (rule CF {RULES[r][2]})")
