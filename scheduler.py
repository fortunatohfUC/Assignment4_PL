"""
Employee Schedule Manager
Python Implementation
"""

import random
from collections import defaultdict

# ─────────────────────────────────────────────
# Constants
# ─────────────────────────────────────────────
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
SHIFTS = ["Morning", "Afternoon", "Evening"]
MAX_DAYS_PER_WEEK = 5
MIN_EMPLOYEES_PER_SHIFT = 2

# ─────────────────────────────────────────────
# Data Structures
# ─────────────────────────────────────────────

class Employee:
    def __init__(self, name, preferences):
        """
        preferences: dict mapping day -> list of shifts in priority order
                     e.g. {"Monday": ["Morning", "Evening", "Afternoon"], ...}
        """
        self.name = name
        self.preferences = preferences   # day -> [shift, ...] (priority ranked)
        self.days_worked = 0
        self.assigned = {}               # day -> shift

    def can_work(self):
        return self.days_worked < MAX_DAYS_PER_WEEK

    def is_free_on(self, day):
        return day not in self.assigned


def collect_employees():
    """Interactively collect employee data from stdin."""
    employees = []
    print("=== Employee Schedule Manager ===")
    print("Enter employee details. Type 'done' when finished.\n")

    while True:
        name = input("Employee name (or 'done'): ").strip()
        if name.lower() == "done":
            break
        if not name:
            continue

        preferences = {}
        print(f"\nEnter shift preferences for {name}.")
        print("For each day enter shifts in priority order separated by commas.")
        print("Shifts: morning, afternoon, evening  (leave blank to skip the day)\n")

        for day in DAYS:
            raw = input(f"  {day}: ").strip().lower()
            if not raw:
                preferences[day] = list(SHIFTS)  # default: no strong preference
                continue
            ranked = []
            for token in raw.split(","):
                token = token.strip().capitalize()
                if token in SHIFTS and token not in ranked:
                    ranked.append(token)
            # Fill in any missing shifts at the end (lowest priority)
            for s in SHIFTS:
                if s not in ranked:
                    ranked.append(s)
            preferences[day] = ranked

        employees.append(Employee(name, preferences))
        print(f"  ✓ {name} added.\n")

    return employees


def build_demo_employees():
    """Return a fixed demo roster so the program runs without user input."""
    roster = [
        ("Alice",   {"Mon":["Morning","Afternoon","Evening"],
                     "Tue":["Afternoon","Morning","Evening"],
                     "Wed":["Morning","Afternoon","Evening"],
                     "Thu":["Evening","Morning","Afternoon"],
                     "Fri":["Morning","Afternoon","Evening"],
                     "Sat":["Afternoon","Evening","Morning"],
                     "Sun":["Evening","Afternoon","Morning"]}),
        ("Bob",     {"Mon":["Afternoon","Evening","Morning"],
                     "Tue":["Morning","Afternoon","Evening"],
                     "Wed":["Evening","Afternoon","Morning"],
                     "Thu":["Morning","Evening","Afternoon"],
                     "Fri":["Afternoon","Morning","Evening"],
                     "Sat":["Morning","Afternoon","Evening"],
                     "Sun":["Morning","Evening","Afternoon"]}),
        ("Carol",   {"Mon":["Evening","Morning","Afternoon"],
                     "Tue":["Evening","Afternoon","Morning"],
                     "Wed":["Afternoon","Morning","Evening"],
                     "Thu":["Afternoon","Evening","Morning"],
                     "Fri":["Evening","Afternoon","Morning"],
                     "Sat":["Evening","Morning","Afternoon"],
                     "Sun":["Afternoon","Morning","Evening"]}),
        ("David",   {"Mon":["Morning","Evening","Afternoon"],
                     "Tue":["Morning","Evening","Afternoon"],
                     "Wed":["Morning","Evening","Afternoon"],
                     "Thu":["Morning","Afternoon","Evening"],
                     "Fri":["Morning","Evening","Afternoon"],
                     "Sat":["Afternoon","Morning","Evening"],
                     "Sun":["Morning","Afternoon","Evening"]}),
        ("Eva",     {"Mon":["Afternoon","Morning","Evening"],
                     "Tue":["Afternoon","Evening","Morning"],
                     "Wed":["Evening","Morning","Afternoon"],
                     "Thu":["Evening","Afternoon","Morning"],
                     "Fri":["Afternoon","Evening","Morning"],
                     "Sat":["Morning","Evening","Afternoon"],
                     "Sun":["Evening","Morning","Afternoon"]}),
        ("Frank",   {"Mon":["Evening","Afternoon","Morning"],
                     "Tue":["Morning","Afternoon","Evening"],
                     "Wed":["Morning","Afternoon","Evening"],
                     "Thu":["Afternoon","Morning","Evening"],
                     "Fri":["Evening","Morning","Afternoon"],
                     "Sat":["Evening","Afternoon","Morning"],
                     "Sun":["Afternoon","Evening","Morning"]}),
        ("Grace",   {"Mon":["Morning","Afternoon","Evening"],
                     "Tue":["Evening","Morning","Afternoon"],
                     "Wed":["Afternoon","Evening","Morning"],
                     "Thu":["Morning","Afternoon","Evening"],
                     "Fri":["Morning","Evening","Afternoon"],
                     "Sat":["Afternoon","Morning","Evening"],
                     "Sun":["Morning","Afternoon","Evening"]}),
        ("Henry",   {"Mon":["Afternoon","Evening","Morning"],
                     "Tue":["Afternoon","Morning","Evening"],
                     "Wed":["Evening","Afternoon","Morning"],
                     "Thu":["Evening","Morning","Afternoon"],
                     "Fri":["Afternoon","Evening","Morning"],
                     "Sat":["Morning","Afternoon","Evening"],
                     "Sun":["Evening","Afternoon","Morning"]}),
    ]

    # Map abbreviated day keys to full names
    day_map = {d[:3]: d for d in DAYS}
    employees = []
    for name, prefs_abbr in roster:
        prefs = {}
        for abbr, ranked in prefs_abbr.items():
            full_day = day_map[abbr]
            prefs[full_day] = ranked
        employees.append(Employee(name, prefs))
    return employees


# ─────────────────────────────────────────────
# Scheduling Engine
# ─────────────────────────────────────────────

def build_schedule(employees):
    """
    Returns schedule: dict[day][shift] -> list[employee_name]
    Also returns conflict_log: list of strings describing resolved conflicts.
    """
    # schedule[day][shift] = list of employee names
    schedule = {day: {shift: [] for shift in SHIFTS} for day in DAYS}
    conflict_log = []

    # ── Pass 1: assign each employee to their preferred shift/day ──────────
    for emp in employees:
        days_assigned = 0
        for day in DAYS:
            if days_assigned >= MAX_DAYS_PER_WEEK:
                break
            ranked = emp.preferences.get(day, SHIFTS[:])
            assigned = False
            for preferred_shift in ranked:
                # No hard cap per shift yet in pass 1 — conflicts resolved later
                if emp.is_free_on(day) and emp.can_work():
                    schedule[day][preferred_shift].append(emp.name)
                    emp.assigned[day] = preferred_shift
                    emp.days_worked += 1
                    days_assigned += 1
                    assigned = True
                    break

    # ── Pass 2: ensure minimum 2 per shift ────────────────────────────────
    for day in DAYS:
        for shift in SHIFTS:
            while len(schedule[day][shift]) < MIN_EMPLOYEES_PER_SHIFT:
                # Find available employees (not already working that day, under limit)
                candidates = [
                    e for e in employees
                    if e.can_work() and e.is_free_on(day)
                ]
                if not candidates:
                    # Try to pull someone who is free but worked their current
                    # preferred shift — last resort: note understaffed
                    conflict_log.append(
                        f"WARNING: {day} {shift} is understaffed "
                        f"(only {len(schedule[day][shift])} employee(s))."
                    )
                    break

                # Pick randomly among candidates
                chosen = random.choice(candidates)
                old_shift = chosen.assigned.get(day)

                # If chosen was already assigned to another shift today, move them
                if old_shift:
                    if old_shift == shift:
                        break  # already here, shouldn't happen
                    schedule[day][old_shift].remove(chosen.name)
                    conflict_log.append(
                        f"CONFLICT RESOLVED: {chosen.name} moved from "
                        f"{day}/{old_shift} to {day}/{shift} (coverage need)."
                    )
                else:
                    # New assignment for this employee
                    chosen.days_worked += 1

                schedule[day][shift].append(chosen.name)
                chosen.assigned[day] = shift

    return schedule, conflict_log


# ─────────────────────────────────────────────
# Output
# ─────────────────────────────────────────────

def print_schedule(schedule, conflict_log, employees):
    width = 72
    print("\n" + "═" * width)
    print("  WEEKLY EMPLOYEE SCHEDULE".center(width))
    print("═" * width)

    for day in DAYS:
        print(f"\n  {'▸ ' + day}")
        print("  " + "─" * (width - 2))
        for shift in SHIFTS:
            names = schedule[day][shift]
            names_str = ", ".join(names) if names else "(nobody assigned)"
            flag = " ⚠" if len(names) < MIN_EMPLOYEES_PER_SHIFT else ""
            print(f"    {shift:<12} │  {names_str}{flag}")

    print("\n" + "═" * width)
    print("  EMPLOYEE SUMMARY".center(width))
    print("═" * width)
    print(f"  {'Name':<12}  {'Days Worked':<12}  Assigned Days")
    print("  " + "─" * (width - 2))
    for emp in sorted(employees, key=lambda e: e.name):
        days_list = ", ".join(
            f"{d[:3]}({s[0]})" for d, s in sorted(emp.assigned.items(),
                                                    key=lambda x: DAYS.index(x[0]))
        )
        print(f"  {emp.name:<12}  {emp.days_worked:<12}  {days_list}")

    if conflict_log:
        print("\n" + "═" * width)
        print("  CONFLICT LOG".center(width))
        print("═" * width)
        for entry in conflict_log:
            print(f"  {entry}")

    print("═" * width + "\n")


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────

def main():
    import sys
    demo_mode = "--demo" in sys.argv

    if demo_mode:
        print("Running in DEMO mode with pre-loaded employees.\n")
        employees = build_demo_employees()
    else:
        employees = collect_employees()
        if len(employees) < 2:
            print("Need at least 2 employees to build a schedule.")
            return

    random.seed(42)  # reproducible random assignments
    schedule, conflict_log = build_schedule(employees)
    print_schedule(schedule, conflict_log, employees)


if __name__ == "__main__":
    main()
