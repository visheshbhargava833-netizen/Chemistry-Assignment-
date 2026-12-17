print("       WATER QUALITY ANALYSIS PROGRAM")

print("\nEnter the following details:")

water_volume = float(input("Enter volume of water sample (mL): "))
edta_volume = float(input("Enter volume of EDTA consumed (mL): "))
edta_molarity = float(input("Enter molarity of EDTA (M): "))


if water_volume <= 0 or edta_volume < 0 or edta_molarity < 0:
    print("\nError: Enter valid positive values.")
else:
    hardness = (edta_volume * edta_molarity * 100000) / water_volume

    print("\n         WATER HARDNESS RESULTS")

    print(f"Total Hardness: {hardness:.2f} mg/L as CaCO3")
    print(f"Total Hardness: {hardness:.2f} ppm")

    if hardness <= 60:
        category = "Soft Water"
    elif hardness <= 120:
        category = "Moderately Hard Water"
    elif hardness <= 180:
        category = "Hard Water"
    else:
        category = "Very Hard Water"

    print(f"Water Category: {category}")


    print("\n       TEMPORARY AND PERMANENT HARDNESS")

    temporary = float(input("Enter temporary hardness (mg/L): "))
    permanent = float(input("Enter permanent hardness (mg/L): "))

    if temporary < 0 or permanent < 0:
        print("Error: Hardness values cannot be negative.")

    else:
        total = temporary + permanent

        if total == 0:
            print("Total hardness is zero. Percentages cannot be calculated.")

        else:
            temporary_percent = (temporary / total) * 100
            permanent_percent = (permanent / total) * 100

            print("\nPercentage Contribution:")
            print(f"Temporary Hardness: {temporary_percent:.2f}%")
            print(f"Permanent Hardness: {permanent_percent:.2f}%")
            