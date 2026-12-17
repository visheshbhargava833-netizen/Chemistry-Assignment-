IR_TABLE = [
    (3200, 3600, "O-H (alcohol / phenol)", "strong, broad"),
    (3300, 3500, "N-H (amine / amide)", "medium"),
    (3250, 3330, "=C-H of alkyne (C-H)", "strong, sharp"),
    (3000, 3100, "=C-H (alkene / aromatic)", "medium"),
    (2850, 3000, "C-H (alkane)", "medium to strong"),
    (2500, 3300, "O-H (carboxylic acid)", "very broad"),
    (2210, 2260, "C\u2261N (nitrile)", "medium, sharp"),
    (2100, 2260, "C\u2261C (alkyne)", "weak to medium"),
    (1650, 1800, "C=O (aldehyde / ketone / acid / ester)", "strong, sharp"),
    (1620, 1680, "C=C (alkene)", "variable"),
    (1450, 1600, "C=C (aromatic ring)", "medium"),
    (1000, 1300, "C-O (alcohol / ether / ester)", "strong"),
    (600, 800, "C-Cl (alkyl halide)", "strong"),
]


def identify(peak):
    """Return all table entries whose range contains the given peak."""
    return [row for row in IR_TABLE if row[0] <= peak <= row[1]]


def identify_menu():
    raw = input("\nEnter IR peak value (cm^-1): ").strip()
    try:
        peak = float(raw)
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
    if peak <= 0:
        print("Wavenumber must be greater than zero.")
        return

    matches = identify(peak)
    if not matches:
        print(f"\nNo functional group found in the table for {peak:g} cm^-1.")
        return

    print(f"\nPeak at {peak:g} cm^-1 -> probable functional group(s):")
    for low, high, group, remark in matches:
        print(f"   - {group}  [{low}-{high} cm^-1, {remark}]")
    if len(matches) > 1:
        print("(Ranges overlap here, so more than one group is possible.)")


def show_table():
    print("\n--- IR ABSORPTION TABLE ---")
    print(f"{'Wavenumber (cm^-1)':<22}{'Functional group'}")
    print("-" * 60)
    for low, high, group, remark in IR_TABLE:
        print(f"{str(low) + ' - ' + str(high):<22}{group}")
    print()


def main():
    while True:
        print("\n===== IR FUNCTIONAL GROUP IDENTIFICATION =====")
        print("1. Enter IR peak and identify functional group")
        print("2. Show IR absorption table")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            identify_menu()
        elif choice == "2":
            show_table()
        elif choice == "3":
            print("Thank you. Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()