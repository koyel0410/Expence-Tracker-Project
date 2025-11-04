from collections import defaultdict

def summarize_by_category(expenses):
    """Summarize total spending per category."""
    if not expenses:
        print("\nNo expenses to summarize.\n")
        return

    summary = defaultdict(float)
    for amount, category, _ in expenses:
        summary[category] += amount

    print("\n--- Expense Summary by Category ---")
    print(f"{'Category':<15}{'Total Amount'}")
    print("-" * 30)

    for category, total in summary.items():
        print(f"{category:<15}{total:.2f}")

    print("-" * 30)