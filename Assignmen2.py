def lime_soda_calculation():

    print("\n===== LIME-SODA PROCESS CALCULATION =====")

    volume = float(input("Enter volume of water to be treated (in litres): "))

    print("\nEnter the concentration of salts in mg/L.")
    print("Enter 0 if a particular salt is absent.\n")

    # Calcium salts
    ca_hco3 = float(input("Calcium Bicarbonate Ca(HCO3)2: "))
    ca_cl2 = float(input("Calcium Chloride CaCl2: "))
    ca_so4 = float(input("Calcium Sulphate CaSO4: "))

    # Magnesium salts
    mg_hco3 = float(input("Magnesium Bicarbonate Mg(HCO3)2: "))
    mg_cl2 = float(input("Magnesium Chloride MgCl2: "))
    mg_so4 = float(input("Magnesium Sulphate MgSO4: "))

    # Molecular weights (g/mol)
    # Lime = Ca(OH)2 = 74
    # Soda = Na2CO3 = 106

    # Lime requirement in mg/L
    lime = (
        ca_hco3 * (74 / 162)
        + mg_hco3 * (148 / 146)
        + mg_cl2 * (74 / 95)
        + mg_so4 * (74 / 120)
    )

    # Soda requirement in mg/L
    soda = (
        ca_cl2 * (106 / 111)
        + ca_so4 * (106 / 136)
        + mg_cl2 * (106 / 95)
        + mg_so4 * (106 / 120)
    )

    # Total chemical requirements in kg
    total_lime = lime * volume / 1000000
    total_soda = soda * volume / 1000000

    print("\n========== CALCULATION RESULTS ==========")

    print(f"Water Volume       : {volume:.2f} litres")
    print(f"Lime Requirement   : {lime:.2f} mg/L")
    print(f"Soda Requirement   : {soda:.2f} mg/L")

    print("\nTotal Chemicals Required:")
    print(f"Lime [Ca(OH)2]     : {total_lime:.4f} kg")
    print(f"Soda [Na2CO3]      : {total_soda:.4f} kg")

    print(f"Total Chemicals    : {total_lime + total_soda:.4f} kg")


# -------------------------------------------------
# PART 2: SOFTENING METHODS COMPARISON
# -------------------------------------------------

def softening_methods():

    while True:

        print("\n===== WATER SOFTENING METHODS =====")
        print("1. Lime-Soda Process")
        print("2. Zeolite Process")
        print("3. Ion Exchange Process")
        print("4. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            print("\n--- LIME-SODA PROCESS ---")

            print("""
Working Principle:
Lime and soda are added to hard water.
They react with dissolved calcium and magnesium
salts to form insoluble precipitates.

Advantages:
1. Economical for treating large quantities of water.
2. Removes both temporary and permanent hardness.
3. Reduces alkalinity and removes some impurities.
""")

        elif choice == "2":

            print("\n--- ZEOLITE PROCESS ---")

            print("""
Working Principle:
Hard water is passed through sodium zeolite.
Calcium and magnesium ions are exchanged with
sodium ions, producing soft water.

Advantages:
1. Simple and easy to operate.
2. No sludge formation during softening.
3. Can be regenerated using common salt solution.
""")

        elif choice == "3":

            print("\n--- ION EXCHANGE PROCESS ---")

            print("""
Working Principle:
Water is passed through cation and anion
exchange resins. These resins remove dissolved
ions and produce demineralized water.

Advantages:
1. Produces highly pure water.
2. Removes almost all dissolved ions.
3. Suitable for high-pressure boiler applications.
""")

        elif choice == "4":
            break

        else:
            print("Invalid choice! Please try again.")


# -------------------------------------------------
# MAIN MENU
# -------------------------------------------------

def main():

    while True:

        print("   BOILER WATER TREATMENT PROGRAM")

        print("1. Calculate Lime and Soda Requirements")
        print("2. Compare Water Softening Methods")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            lime_soda_calculation()

        elif choice == "2":
            softening_methods()

        elif choice == "3":
            print("\nThank you for using the program!")
            break

        else:
            print("\nInvalid choice! Please enter 1, 2 or 3.")


# Run the program
main()
