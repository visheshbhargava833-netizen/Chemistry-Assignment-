SYMBOLS = [
    "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne",
    "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca",
    "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn",
    "Ga", "Ge", "As", "Se", "Br", "Kr", "Rb", "Sr", "Y", "Zr",
    "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag", "Cd", "In", "Sn",
    "Sb", "Te", "I", "Xe", "Cs", "Ba", "La", "Ce", "Pr", "Nd",
    "Pm", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm", "Yb",
    "Lu", "Hf", "Ta", "W", "Re", "Os", "Ir", "Pt", "Au", "Hg",
    "Tl", "Pb", "Bi", "Po", "At", "Rn", "Fr", "Ra", "Ac", "Th",
    "Pa", "U", "Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es", "Fm",
    "Md", "No", "Lr", "Rf", "Db", "Sg", "Bh", "Hs", "Mt", "Ds",
    "Rg", "Cn", "Nh", "Fl", "Mc", "Lv", "Ts", "Og",
]

# Aufbau (Madelung, n + l rule) filling order
AUFBAU_ORDER = [
    (1, "s"), (2, "s"), (2, "p"), (3, "s"), (3, "p"), (4, "s"), (3, "d"),
    (4, "p"), (5, "s"), (4, "d"), (5, "p"), (6, "s"), (4, "f"), (5, "d"),
    (6, "p"), (7, "s"), (5, "f"), (6, "d"), (7, "p"),
]
CAPACITY = {"s": 2, "p": 6, "d": 10, "f": 14}

NOBLE_GASES = [(86, "Rn"), (54, "Xe"), (36, "Kr"), (18, "Ar"), (10, "Ne"), (2, "He")]

# Common d-block exceptions (half-filled / fully-filled stability)
EXCEPTIONS = {
    24: "[Ar] 3d5 4s1",
    29: "[Ar] 3d10 4s1",
    41: "[Kr] 4d4 5s1",
    42: "[Kr] 4d5 5s1",
    44: "[Kr] 4d7 5s1",
    45: "[Kr] 4d8 5s1",
    46: "[Kr] 4d10",
    47: "[Kr] 4d10 5s1",
    78: "[Xe] 4f14 5d9 6s1",
    79: "[Xe] 4f14 5d10 6s1",
}

SUPERSCRIPT = str.maketrans("0123456789", "\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079")


def fmt(n, l, e):
    """Format one subshell, e.g. 3d5 -> 3d with superscript 5."""
    return f"{n}{l}{str(e).translate(SUPERSCRIPT)}"


def aufbau_config(z):
    """Return list of (n, l, electrons) filled according to the Aufbau principle."""
    remaining = z
    config = []
    for n, l in AUFBAU_ORDER:
        if remaining <= 0:
            break
        e = min(CAPACITY[l], remaining)
        config.append((n, l, e))
        remaining -= e
    return config


def full_config_string(config):
    """Full configuration in order of increasing n (spectroscopic order)."""
    ordered = sorted(config, key=lambda t: (t[0], "spdf".index(t[1])))
    return " ".join(fmt(n, l, e) for n, l, e in ordered)


def shorthand_config_string(z, config):
    """Noble-gas core shorthand, e.g. [Ar] 3d5 4s2."""
    core = None
    for zn, sym in NOBLE_GASES:
        if z > zn:
            core = (zn, sym)
            break
    if core is None:
        return full_config_string(config)
    # Remove the electrons belonging to the core
    core_cfg = aufbau_config(core[0])
    core_map = {(n, l): e for n, l, e in core_cfg}
    rest = []
    for n, l, e in config:
        left = e - core_map.get((n, l), 0)
        if left > 0:
            rest.append((n, l, left))
    rest.sort(key=lambda t: (t[0], "spdf".index(t[1])))
    return f"[{core[1]}] " + " ".join(fmt(n, l, e) for n, l, e in rest)


def period_of(config):
    return max(n for n, l, e in config)


def block_of(config):
    """Block = type of the last subshell filled (Aufbau)."""
    return config[-1][1]


def valence_electrons(z, config):
    block = block_of(config)
    period = period_of(config)
    if block in ("s", "p"):
        # electrons in the outermost shell (He has 2)
        return sum(e for n, l, e in config if n == period)
    # d and f block: electrons outside the noble-gas core
    core_z = 0
    for zn, _ in NOBLE_GASES:
        if z > zn:
            core_z = zn
            break
    return z - core_z


def classify(z, config):
    block = block_of(config)
    if block in ("s", "p"):
        if z in (2, 10, 18, 36, 54, 86, 118):
            return "Representative element (noble gas)"
        return "Representative element (main group)"
    if block == "d":
        if z in (30, 48, 80, 112):
            return "d-block element (Group 12; often not counted as a true transition element)"
        return "Transition element"
    return "Inner-transition element"


def show_element(z):
    config = aufbau_config(z)
    symbol = SYMBOLS[z - 1]
    print("\n" + "=" * 62)
    print(f"Atomic number          : {z}")
    print(f"Element symbol         : {symbol}")
    print(f"Electronic config      : {full_config_string(config)}")
    print(f"Shorthand (Aufbau)     : {shorthand_config_string(z, config)}")
    if z in EXCEPTIONS:
        print(f"Actual (experimental)  : {EXCEPTIONS[z]}  <-- exception to Aufbau")
    print(f"Period                 : {period_of(config)}")
    print(f"Block                  : {block_of(config)}-block")
    print(f"Valence electrons      : {valence_electrons(z, config)}")
    print(f"Classification         : {classify(z, config)}")
    if z == 2:
        print("Note: He is s-block by configuration but is placed with Group 18.")
    print("=" * 62)


def calculator():
    raw = input("\nEnter atomic number (1-118): ").strip()
    if not raw.isdigit():
        print("Invalid input. Please enter a whole number.")
        return
    z = int(raw)
    if not 1 <= z <= 118:
        print("Atomic number must be between 1 and 118.")
        return
    show_element(z)


def first_20_table():
    print("\n--- FIRST 20 ELEMENTS ---")
    print(f"{'Z':<4}{'Symbol':<8}{'Electronic configuration':<28}{'Valence e-':<10}")
    print("-" * 52)
    for z in range(1, 21):
        config = aufbau_config(z)
        print(f"{z:<4}{SYMBOLS[z - 1]:<8}{full_config_string(config):<28}"
              f"{valence_electrons(z, config):<10}")
    print()


def main():
    while True:
        print("\n===== ELECTRONIC CONFIGURATION & PERIODIC PROPERTIES CALCULATOR =====")
        print("1. Enter atomic number (configuration, period, block, valence e-, class)")
        print("2. Display first 20 elements database")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            calculator()
        elif choice == "2":
            first_20_table()
        elif choice == "3":
            print("Thank you. Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()