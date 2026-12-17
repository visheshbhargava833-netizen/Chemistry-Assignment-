import math


def calculate_vi(v40, v100, L, H):

    if v40 <= 0 or v100 <= 0:
        return None

    if L <= 0 or H <= 0 or L == H:
        return None

    # VI calculation for VI <= 100
    if v40 >= H:
        VI = ((L - v40) / (L - H)) * 100

    # VI calculation for VI > 100
    else:
       print("\nVI is greater than 100.")
       VI = float(input("Enter VI from the standard ASTM reference table: "))

    return VI


def lubricant_details(name):

    print(f"\n===== ENTER DETAILS OF {name} =====")

    v40 = float(input("Enter kinematic viscosity at 40°C (cSt): "))
    v100 = float(input("Enter kinematic viscosity at 100°C (cSt): "))

    if v40 <= 0 or v100 <= 0:
        print("Viscosity values must be positive.")
        return None

    # Calculate viscosity ratio
    ratio = v40 / v100

    print("\nEnter ASTM reference values for VI calculation.")
    print("These values depend on viscosity at 100°C.")

    L = float(input("Enter L value (VI = 0 reference): "))
    H = float(input("Enter H value (VI = 100 reference): "))

    VI = calculate_vi(v40, v100, L, H)

    if VI is None:
        print("Invalid reference values.")
        return None

    # Flash and fire points
    flash = float(input("\nEnter flash point (°C): "))
    fire = float(input("Enter fire point (°C): "))

    # Cloud and pour points
    cloud = float(input("Enter cloud point (°C): "))
    pour = float(input("Enter pour point (°C): "))

    return {
        "name": name,
        "v40": v40,
        "v100": v100,
        "ratio": ratio,
        "VI": VI,
        "flash": flash,
        "fire": fire,
        "cloud": cloud,
        "pour": pour
    }

def display_details(data):

    print("\n========== LUBRICANT RESULTS ==========")

    print("Lubricant:", data["name"])

    print(f"Kinematic Viscosity at 40°C : {data['v40']} cSt")
    print(f"Kinematic Viscosity at 100°C: {data['v100']} cSt")

    print(f"Viscosity Ratio             : {data['ratio']:.2f}")
    print(f"Viscosity Index (VI)        : {data['VI']:.2f}")

    print("\nTemperature Properties:")

    print(f"Flash Point : {data['flash']} °C")
    print(f"Fire Point  : {data['fire']} °C")

    if data["fire"] > data["flash"]:
        print("Result: Fire point is higher than flash point.")
    else:
        print("Result: Fire point is NOT higher than flash point.")

    print(f"Cloud Point : {data['cloud']} °C")
    print(f"Pour Point  : {data['pour']} °C")


def main():

    while True:

        print("\n======================================")
        print("   LUBRICANT PROPERTY CALCULATOR")
        print("======================================")

        print("1. Calculate Lubricant Properties")
        print("2. Compare Two Lubricants")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            lubricant = lubricant_details("LUBRICANT")

            if lubricant is not None:
                display_details(lubricant)

        elif choice == "2":

            print("\nEnter details of first lubricant:")
            lubricant1 = lubricant_details("LUBRICANT 1")

            if lubricant1 is None:
                continue

            print("\nEnter details of second lubricant:")
            lubricant2 = lubricant_details("LUBRICANT 2")

            if lubricant2 is None:
                continue

            display_details(lubricant1)
            display_details(lubricant2)

            print("\n========== COMPARISON ==========")

            print(f"Lubricant 1 VI: {lubricant1['VI']:.2f}")
            print(f"Lubricant 2 VI: {lubricant2['VI']:.2f}")

            if lubricant1["VI"] > lubricant2["VI"]:
                print("\nLubricant 1 has a higher Viscosity Index.")

            elif lubricant2["VI"] > lubricant1["VI"]:
                print("\nLubricant 2 has a higher Viscosity Index.")

            else:
                print("\nBoth lubricants have equal Viscosity Index.")

        elif choice == "3":

            print("\nThank you for using the program!")
            break

        else:
            print("\nInvalid choice! Please enter 1, 2 or 3.")


# Execute program
main()