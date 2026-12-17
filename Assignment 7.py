def get_positive_float(prompt, allow_zero=False):
    """Keep asking until the user enters a valid number."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if value < 0 or (value == 0 and not allow_zero):
            print("Value must be greater than zero." if not allow_zero
                  else "Value cannot be negative.")
            continue
        return value


def calculate_concentration(absorbance, epsilon, path_length):
    return absorbance / (epsilon * path_length)


def main():
    print("=== Beer-Lambert Law Calculator (A = e * c * l) ===")
    while True:
        absorbance = get_positive_float("\nEnter absorbance (A): ", allow_zero=True)
        epsilon = get_positive_float("Enter molar absorptivity (L mol^-1 cm^-1): ")
        path_length = get_positive_float("Enter path length (cm): ")

        conc = calculate_concentration(absorbance, epsilon, path_length)

        print("\n--- Result ---")
        print(f"Absorbance (A)           : {absorbance}")
        print(f"Molar absorptivity (e)   : {epsilon} L mol^-1 cm^-1")
        print(f"Path length (l)          : {path_length} cm")
        print(f"Concentration (c)        : {conc:.4e} mol/L")

        again = input("\nCalculate another? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you. Exiting program.")
            break


if __name__ == "__main__":
    main()