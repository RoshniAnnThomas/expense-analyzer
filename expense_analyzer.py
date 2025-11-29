import csv

CATEGORIES = {
    "food": ["restaurant", "hotel", "snacks", "groceries", "tea", "coffee"],
    "travel": ["bus", "train", "auto", "ola", "uber", "fuel"],
    "shopping": ["clothes", "dress", "shoes", "accessories", "amazon", "flipkart"],
    "entertainment": ["movie", "games", "netflix", "music"],
    "bills": ["electricity", "recharge", "wifi", "water"],
}

def auto_categorize(item):
    item = item.lower()
    for cat, keywords in CATEGORIES.items():
        for k in keywords:
            if k in item:
                return cat
    return "other"


def input_expenses():
    expenses = []
    print("\nEnter your monthly expenses (type 'done' to finish):")
    
    while True:
        item = input("\nExpense description: ").strip()
        if item.lower() == "done":
            break

        try:
            amount = float(input("Amount: "))
        except:
            print("Invalid amount. Try again.")
            continue

        category = auto_categorize(item)
        expenses.append((item, amount, category))
        print(f"→ categorized as: {category}")

    return expenses


def analyze(expenses):
    summary = {}
    total = 0

    for _, amount, category in expenses:
        summary[category] = summary.get(category, 0) + amount
        total += amount

    return summary, total


def show_report(expenses, summary, total):
    print("\n================ Expense Report ================")
    print("\nDetailed List:")
    print("{:<20} {:<10} {:<15}".format("Item", "Amount", "Category"))
    print("-" * 50)

    for item, amt, cat in expenses:
        print("{:<20} {:<10} {:<15}".format(item, amt, cat))

    print("\nCategory Breakdown:")
    for cat, amt in summary.items():
        percent = (amt / total) * 100
        print(f"- {cat.capitalize():<12}: ₹{amt}  ({percent:.2f}%)")

    biggest_cat = max(summary, key=summary.get)
    print(f"\n⚠ Overspending area: {biggest_cat.upper()}")

    print(f"\nTotal spending: ₹{total}")
    print("Estimated possible savings (20% rule): ₹{:.2f}".format(total * 0.20))
    print("\n===============================================\n")


def export_csv(expenses):
    with open("expenses_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Item", "Amount", "Category"])
        writer.writerows(expenses)
    print("CSV exported as expenses_export.csv")

import matplotlib.pyplot as plt

def generate_pie_chart(summary):
    labels = list(summary.keys())
    sizes = list(summary.values())

    plt.figure(figsize=(6, 6))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%')
    plt.title("Expense Distribution")
    plt.savefig("expense_chart.png")
    plt.close()

    print("\nPie chart saved as expense_chart.png")


def main():
    print("\n=== EXPENSE ANALYZER ===")
    expenses = input_expenses()
    
    if not expenses:
        print("No expenses entered.")
        return
    
    summary, total = analyze(expenses)
    show_report(expenses, summary, total)
    generate_pie_chart(summary)

    choice = input("Export to CSV? (y/n): ").lower()
    if choice == "y":
        export_csv(expenses)

    print("\nDone.\n")


if __name__ == "__main__":
    main()
