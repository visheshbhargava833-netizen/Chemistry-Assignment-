POLYMERS = {
    "pvc": {
        "name": "PVC (Polyvinyl chloride)",
        "type": "Thermoplastic",
        "monomers": "Vinyl chloride (CH2=CHCl)",
        "properties": [
            "Rigid in pure form; flexible when plasticizers are added",
            "Good chemical and weather resistance",
            "Good electrical insulator, flame retardant",
            "Low cost",
        ],
        "applications": [
            "Water pipes and conduits",
            "Electrical cable insulation",
            "Window frames, flooring, raincoats",
        ],
        "biodegradable": False,
    },
    "pmma": {
        "name": "PMMA (Polymethyl methacrylate, Plexiglass/Perspex)",
        "type": "Thermoplastic",
        "monomers": "Methyl methacrylate (CH2=C(CH3)COOCH3)",
        "properties": [
            "Highly transparent (about 92% light transmission)",
            "Hard, rigid, good weather and UV resistance",
            "Lighter than glass and shatter-resistant",
        ],
        "applications": [
            "Aircraft windows, lenses, skylights",
            "Display signs, light covers, aquariums",
            "Dentures and bone cement",
        ],
        "biodegradable": False,
    },
    "teflon": {
        "name": "Teflon (PTFE, Polytetrafluoroethylene)",
        "type": "Thermoplastic",
        "monomers": "Tetrafluoroethylene (CF2=CF2)",
        "properties": [
            "Excellent chemical resistance (inert to most chemicals)",
            "Very low coefficient of friction (non-stick)",
            "High melting point (about 327 C), good electrical insulator",
        ],
        "applications": [
            "Non-stick coating on cookware",
            "Gaskets, seals, bearings and valve linings",
            "Insulation for high-frequency cables",
        ],
        "biodegradable": False,
    },
    "nylon-6": {
        "name": "Nylon-6 (Polycaprolactam)",
        "type": "Thermoplastic",
        "monomers": "Caprolactam (ring-opening polymerization)",
        "properties": [
            "High tensile strength, toughness and elasticity",
            "Good abrasion resistance",
            "Absorbs moisture; melting point about 220 C",
        ],
        "applications": [
            "Tyre cords, ropes, fishing nets",
            "Textile fibres and carpets",
            "Gears and machine parts",
        ],
        "biodegradable": False,
    },
    "nylon-6,6": {
        "name": "Nylon-6,6",
        "type": "Thermoplastic",
        "monomers": "Hexamethylenediamine + Adipic acid",
        "properties": [
            "Higher strength and melting point (about 265 C) than Nylon-6",
            "Excellent wear and abrasion resistance",
            "Good fibre-forming ability; low friction",
        ],
        "applications": [
            "Gears, bearings, bushes",
            "Parachutes, fabrics, brush bristles",
            "Automobile and electrical components",
        ],
        "biodegradable": False,
    },
    "polyester": {
        "name": "Polyester (PET / Terylene / Dacron)",
        "type": "Thermoplastic",
        "monomers": "Ethylene glycol + Terephthalic acid",
        "properties": [
            "High strength and crease/wrinkle resistance",
            "Good resistance to chemicals and moisture",
            "Low moisture absorption; good dimensional stability",
        ],
        "applications": [
            "Textile fibres and fabrics",
            "Bottles and food packaging",
            "Films, sails, tyre cords",
        ],
        "biodegradable": False,
    },
    "phenol-formaldehyde resin": {
        "name": "Phenol-formaldehyde resin (Bakelite)",
        "type": "Thermosetting",
        "monomers": "Phenol + Formaldehyde",
        "properties": [
            "Hard, rigid and brittle; cannot be remoulded once set",
            "Heat resistant and good electrical insulator",
            "Resistant to acids and water",
        ],
        "applications": [
            "Electrical switches, plugs and sockets",
            "Handles of utensils, laminates",
            "Brake linings, adhesives",
        ],
        "biodegradable": False,
    },
    "urea-formaldehyde resin": {
        "name": "Urea-formaldehyde resin",
        "type": "Thermosetting",
        "monomers": "Urea + Formaldehyde",
        "properties": [
            "Hard, colourless and can be easily coloured",
            "Good electrical insulation",
            "Scratch resistant; cannot be remoulded",
        ],
        "applications": [
            "Adhesives for plywood and particle board",
            "Electrical fittings, buttons, bottle caps",
            "Laminates and moulded articles",
        ],
        "biodegradable": False,
    },
    "buna-n": {
        "name": "Buna-N (Nitrile rubber, NBR)",
        "type": "Elastomer (vulcanized; cross-linked, thermosetting in nature)",
        "monomers": "1,3-Butadiene + Acrylonitrile",
        "properties": [
            "Excellent resistance to oils, fuels and solvents",
            "Good abrasion resistance and tensile strength",
            "Poor resistance to ozone and weathering",
        ],
        "applications": [
            "Oil seals, gaskets and O-rings",
            "Fuel hoses and tank linings",
            "Oil-resistant gloves and conveyor belts",
        ],
        "biodegradable": False,
    },
    "buna-s": {
        "name": "Buna-S (SBR, Styrene-butadiene rubber)",
        "type": "Elastomer (vulcanized; cross-linked, thermosetting in nature)",
        "monomers": "1,3-Butadiene + Styrene (about 75:25)",
        "properties": [
            "Good abrasion resistance and ageing stability",
            "Good mechanical strength when reinforced with carbon black",
            "Poor resistance to oils and ozone",
        ],
        "applications": [
            "Automobile tyres and tubes",
            "Footwear soles and heels",
            "Conveyor belts, hoses, flooring",
        ],
        "biodegradable": False,
    },
    # ---- Biodegradable polymers (additional task) ----
    "pla": {
        "name": "PLA (Polylactic acid)",
        "type": "Thermoplastic",
        "monomers": "Lactic acid (2-hydroxypropanoic acid)",
        "properties": [
            "Biodegradable and compostable; made from renewable resources",
            "Good stiffness and transparency",
            "Low heat resistance (softens at about 60 C)",
        ],
        "applications": [
            "Food packaging, disposable cutlery",
            "Surgical sutures and implants",
            "3D-printing filament",
        ],
        "biodegradable": True,
    },
    "phbv": {
        "name": "PHBV (Poly-beta-hydroxybutyrate-co-beta-hydroxyvalerate)",
        "type": "Thermoplastic",
        "monomers": "3-Hydroxybutanoic acid + 3-Hydroxypentanoic acid",
        "properties": [
            "Biodegradable by microorganisms",
            "Less brittle and tougher than PHB alone",
            "Biocompatible",
        ],
        "applications": [
            "Specialty packaging",
            "Orthopaedic devices",
            "Controlled drug release capsules",
        ],
        "biodegradable": True,
    },
    "nylon-2-nylon-6": {
        "name": "Nylon-2-nylon-6",
        "type": "Thermoplastic",
        "monomers": "Glycine (H2N-CH2-COOH) + Amino caproic acid (H2N-(CH2)5-COOH)",
        "properties": [
            "Alternating polyamide of two amino acids",
            "Biodegradable due to peptide-like linkages",
        ],
        "applications": [
            "Biodegradable packaging and fibres",
            "Medical uses such as sutures",
        ],
        "biodegradable": True,
    },
    "pcl": {
        "name": "PCL (Polycaprolactone)",
        "type": "Thermoplastic",
        "monomers": "epsilon-Caprolactone",
        "properties": [
            "Biodegradable polyester with low melting point (about 60 C)",
            "Flexible and easy to process",
        ],
        "applications": [
            "Drug delivery systems",
            "Tissue engineering scaffolds",
            "Biodegradable bags and films",
        ],
        "biodegradable": True,
    },
}

# Alternative names a user might type
ALIASES = {
    "polyvinyl chloride": "pvc",
    "plexiglass": "pmma",
    "perspex": "pmma",
    "polymethyl methacrylate": "pmma",
    "ptfe": "teflon",
    "nylon 6": "nylon-6",
    "nylon6": "nylon-6",
    "nylon 6,6": "nylon-6,6",
    "nylon-66": "nylon-6,6",
    "nylon 66": "nylon-6,6",
    "nylon66": "nylon-6,6",
    "nylon6,6": "nylon-6,6",
    "pet": "polyester",
    "terylene": "polyester",
    "dacron": "polyester",
    "bakelite": "phenol-formaldehyde resin",
    "phenol formaldehyde": "phenol-formaldehyde resin",
    "phenol-formaldehyde": "phenol-formaldehyde resin",
    "pf resin": "phenol-formaldehyde resin",
    "urea formaldehyde": "urea-formaldehyde resin",
    "urea-formaldehyde": "urea-formaldehyde resin",
    "uf resin": "urea-formaldehyde resin",
    "buna n": "buna-n",
    "nbr": "buna-n",
    "nitrile rubber": "buna-n",
    "buna s": "buna-s",
    "sbr": "buna-s",
    "polylactic acid": "pla",
    "nylon 2 nylon 6": "nylon-2-nylon-6",
    "nylon-2,nylon-6": "nylon-2-nylon-6",
    "polycaprolactone": "pcl",
}


def find_polymer(user_input):
    """Return the polymer record for the given name, or None."""
    key = user_input.strip().lower()
    key = ALIASES.get(key, key)
    return POLYMERS.get(key)


def display_polymer(p):
    print("\n" + "=" * 60)
    print(f"Polymer         : {p['name']}")
    print(f"Classification  : {p['type']}")
    print(f"Biodegradable   : {'Yes' if p['biodegradable'] else 'No'}")
    print(f"Monomer(s)      : {p['monomers']}")
    print("Important properties:")
    for item in p["properties"]:
        print(f"   - {item}")
    print("Engineering applications:")
    for item in p["applications"]:
        print(f"   - {item}")
    print("=" * 60)


def list_polymers(biodegradable):
    title = "BIODEGRADABLE" if biodegradable else "NON-BIODEGRADABLE"
    print(f"\n--- {title} POLYMERS ---")
    count = 0
    for p in POLYMERS.values():
        if p["biodegradable"] == biodegradable:
            count += 1
            print(f"{count}. {p['name']}  [{p['type']}]")
    print()


def list_all():
    print("\n--- ALL POLYMERS IN DATABASE ---")
    for i, p in enumerate(POLYMERS.values(), 1):
        tag = "Biodegradable" if p["biodegradable"] else "Non-biodegradable"
        print(f"{i:2}. {p['name']}  [{p['type']}] ({tag})")
    print()


def search_polymer():
    name = input("\nEnter polymer name: ")
    p = find_polymer(name)
    if p is None:
        print("Polymer not found. Choose option 3 to see available polymers.")
    else:
        display_polymer(p)


def main():
    while True:
        print("\n===== POLYMER IDENTIFICATION SYSTEM =====")
        print("1. Identify a polymer (enter name)")
        print("2. Show biodegradable polymers")
        print("3. Show all polymers")
        print("4. Show non-biodegradable polymers")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            search_polymer()
        elif choice == "2":
            list_polymers(True)
        elif choice == "3":
            list_all()
        elif choice == "4":
            list_polymers(False)
        elif choice == "5":
            print("Thank you. Exiting program.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()