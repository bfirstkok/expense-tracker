#!/usr/bin/env python3
"""
expense-tracker: Track income and expenses from the command line.
Data stored in expenses.json.
"""

import json
import os
import sys
from datetime import datetime

DATA_FILE = "expenses.json"

CATEGORIES = ["Food", "Transport", "Shopping", "Health", "Entertainment", "Bills", "Income", "Other"]


def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(records):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)


def add_record(amount, category, note=""):
    records = load_data()
    record = {
        "id": len(records) + 1,
        "amount": float(amount),
        "type": "income" if float(amount) > 0 else "expense",
        "category": category,
        "note": note,
        "date": datetime.now().strftime("%Y-%m-%d"),
    }
    records.append(record)
    save_data(records)
    sign = "+" if record["amount"] > 0 else ""
    print(f"  ✅ Added [{record['id']}] {sign}{record['amount']:.2f}  {category}  {note}")


def list_records(limit=20):
    records = load_data()
    if not records:
        print("  📭 No records yet.")
        return
    print(f"\n  {'ID':<4} {'Date':<12} {'Type':<8} {'Amount':>10}  {'Category':<14} Note")
    print("  " + "-" * 65)
    for r in records[-limit:]:
        sign = "+" if r["amount"] > 0 else ""
        color = "💚" if r["amount"] > 0 else "🔴"
        print(f"  {r['id']:<4} {r['date']:<12} {color:<2} {sign}{r['amount']:>9.2f}  {r['category']:<14} {r['note']}")
    print()


def summary():
    records = load_data()
    if not records:
        print("  No data.")
        return

    income = sum(r["amount"] for r in records if r["amount"] > 0)
    expense = sum(r["amount"] for r in records if r["amount"] < 0)
    balance = income + expense

    print(f"\n  {'=' * 35}")
    print(f"  💚 Total Income  : +{income:>10.2f}")
    print(f"  🔴 Total Expense :  {expense:>10.2f}")
    print(f"  {'─' * 35}")
    sign = "+" if balance >= 0 else ""
    print(f"  💰 Balance       : {sign}{balance:>10.2f}")
    print(f"  {'=' * 35}")

    print("\n  By Category:")
    cats = {}
    for r in records:
        cats[r["category"]] = cats.get(r["category"], 0) + r["amount"]
    for cat, total in sorted(cats.items(), key=lambda x: x[1]):
        sign = "+" if total >= 0 else ""
        print(f"    {cat:<14} {sign}{total:.2f}")
    print()


def delete_record(record_id):
    records = load_data()
    new_records = [r for r in records if r["id"] != record_id]
    if len(new_records) == len(records):
        print(f"  ❌ ID {record_id} not found.")
        return
    save_data(new_records)
    print(f"  🗑  Deleted record {record_id}.")


def print_help():
    print("""
  Usage:
    python tracker.py add <amount> <category> [note]
    python tracker.py list [limit]
    python tracker.py summary
    python tracker.py delete <id>

  Amount: positive = income, negative = expense
    e.g.  add 5000 Income "Salary"
    e.g.  add -120.50 Food "Lunch"

  Categories:
    Food, Transport, Shopping, Health, Entertainment, Bills, Income, Other
""")


def main():
    if len(sys.argv) < 2:
        list_records()
        return

    cmd = sys.argv[1].lower()

    if cmd == "add":
        if len(sys.argv) < 4:
            print("  Usage: python tracker.py add <amount> <category> [note]")
        else:
            note = " ".join(sys.argv[4:]) if len(sys.argv) > 4 else ""
            add_record(sys.argv[2], sys.argv[3], note)
    elif cmd == "list":
        limit = int(sys.argv[2]) if len(sys.argv) > 2 else 20
        list_records(limit)
    elif cmd == "summary":
        summary()
    elif cmd == "delete":
        delete_record(int(sys.argv[2]))
    elif cmd == "help":
        print_help()
    else:
        print(f"  Unknown command: {cmd}")
        print_help()


if __name__ == "__main__":
    main()
