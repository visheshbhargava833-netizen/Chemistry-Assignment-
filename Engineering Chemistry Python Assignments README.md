# Engineering Chemistry Python Assignments

A collection of 8 interactive Python command-line programs covering fundamental calculations, reference databases, and concepts in **Engineering Chemistry** and **Spectroscopy**. Each script is standalone and requires only Python 3 standard libraries.

---

## 📋 Table of Contents

1. [Overview of Assignments](#overview-of-assignments)
2. [Prerequisites](#prerequisites)
3. [How to Run](#how-to-run)
4. [Detailed Program Descriptions](#detailed-program-descriptions)
   - [Assignment 1: Water Quality Analysis](#assignment-1-water-quality-analysis)
   - [Assignment 2: Boiler Water Treatment (Lime-Soda Process)](#assignment-2-boiler-water-treatment-lime-soda-process)
   - [Assignment 3: Lubricant Property Calculator](#assignment-3-lubricant-property-calculator)
   - [Assignment 4: Polymer Identification System](#assignment-4-polymer-identification-system)
   - [Assignment 5: Electronic Configuration & Periodic Properties](#assignment-5-electronic-configuration--periodic-properties)
   - [Assignment 6: Wavelength to Frequency & Wavenumber Converter](#assignment-6-wavelength-to-frequency--wavenumber-converter)
   - [Assignment 7: Beer–Lambert Law Calculator](#assignment-7-beerlambert-law-calculator)
   - [Assignment 8: IR Functional Group Identification](#assignment-8-ir-functional-group-identification)

---

## 📁 Overview of Assignments

| File | Topic | Key Functionality |
| :--- | :--- | :--- |
| `Assignment 1.py` | Water Quality Analysis | Calculates total hardness (EDTA titration), classifies water, and computes temporary/permanent hardness percentages. |
| `Assignmen2.py` | Boiler Water Treatment | Calculates Lime ($\text{Ca(OH)}_2$) and Soda ($\text{Na}_2\text{CO}_3$) requirements and compares softening methods. |
| `Assignment 3.py` | Lubricant Properties | Computes Viscosity Ratio and Viscosity Index (VI), records thermal properties, and compares two lubricants. |
| `Assignment 4.py` | Polymer Database | Interactive lookup tool for 14 thermoplastic, thermosetting, elastomeric, and biodegradable polymers (supports aliases). |
| `Assignment 5.py` | Periodic Properties | Generates Aufbau & noble-gas shorthand electron configurations (with d-block exceptions), period, block, and valence electrons for $Z=1\text{--}118$. |
| `Assignment 6.py` | Spectroscopy Converter | Converts wavelength ($\mu\text{m}$) into frequency ($\text{Hz}$) and wavenumber ($\text{cm}^{-1}$). |
| `Assignment 7.py` | Beer–Lambert Law | Solves for molar concentration ($c$) given absorbance ($A$), molar absorptivity ($\varepsilon$), and path length ($l$). |
| `Assignment 8.py` | IR Spectroscopy | Identifies probable organic functional groups from an IR absorption peak ($\text{cm}^{-1}$) and displays a reference table. |

*(Note: `Assignmen2.py` retains its original filename without the letter `t`.)*

---

## ⚙️ Prerequisites

- **Python 3.6+** (uses f-strings and Unicode superscripts)
- No external packages or third-party libraries are required.

---

## 🚀 How to Run

Open a terminal in the directory containing the files and run any script with Python:

```bash
python "Assignment 1.py"
python "Assignmen2.py"
python "Assignment 3.py"
python "Assignment 4.py"
python "Assignment 5.py"
python "Assignment 6.py"
python "Assignment 7.py"
python "Assignment 8.py"
```

*(On macOS/Linux, you may need to use `python3` instead of `python`.)*

---

## 🔬 Detailed Program Descriptions

### Assignment 1: Water Quality Analysis
**File:** `Assignment 1.py`

Calculates total water hardness from EDTA titration data using the formula:
$$\text{Total Hardness (mg/L as CaCO}_3\text{)} = \frac{V_{\text{EDTA}} \times M_{\text{EDTA}} \times 100000}{V_{\text{water}}}$$

- **Features:**
  - Outputs hardness in both $\text{mg/L as CaCO}_3$ and $\text{ppm}$.
  - Categorizes water as *Soft* ($\le 60$), *Moderately Hard* ($\le 120$), *Hard* ($\le 180$), or *Very Hard* ($> 180$).
  - Calculates the percentage contribution of temporary and permanent hardness.
  - Validates against negative or zero sample volumes.

---

### Assignment 2: Boiler Water Treatment (Lime-Soda Process)
**File:** `Assignmen2.py`

A menu-driven program for industrial boiler water softening calculations and theory.

- **Option 1 – Lime-Soda Calculation:**
  - Accepts water volume (litres) and concentrations ($\text{mg/L}$) of $\text{Ca(HCO}_3)_2$, $\text{CaCl}_2$, $\text{CaSO}_4$, $\text{Mg(HCO}_3)_2$, $\text{MgCl}_2$, and $\text{MgSO}_4$.
  - Computes Lime ($\text{Ca(OH)}_2$, MW $= 74$) and Soda ($\text{Na}_2\text{CO}_3$, MW $= 106$) requirements in both $\text{mg/L}$ and total $\text{kg}$:
    $$\text{Lime (mg/L)} = \text{Ca(HCO}_3)_2\frac{74}{162} + \text{Mg(HCO}_3)_2\frac{148}{146} + \text{MgCl}_2\frac{74}{95} + \text{MgSO}_4\frac{74}{120}$$
    $$\text{Soda (mg/L)} = \text{CaCl}_2\frac{106}{111} + \text{CaSO}_4\frac{106}{136} + \text{MgCl}_2\frac{106}{95} + \text{MgSO}_4\frac{106}{120}$$
- **Option 2 – Softening Methods Comparison:**
  - Displays working principles and advantages of the *Lime-Soda*, *Zeolite*, and *Ion Exchange* processes.

---

### Assignment 3: Lubricant Property Calculator
**File:** `Assignment 3.py`

Evaluates and compares lubricants based on viscosity and thermal properties.

- **Features:**
  - Calculates **Viscosity Ratio** ($V_{40}/V_{100}$) and **Viscosity Index (VI)**:
    $$\text{VI} = \frac{L - V_{40}}{L - H} \times 100 \quad (\text{for } V_{40} \ge H)$$
  - Prompts for standard ASTM table values when $\text{VI} > 100$.
  - Records and checks **Flash Point**, **Fire Point**, **Cloud Point**, and **Pour Point**.
  - Includes a comparison mode to evaluate two lubricants side-by-side by Viscosity Index.

---

### Assignment 4: Polymer Identification System
**File:** `Assignment 4.py`

An interactive dictionary database of **14 engineering polymers** (10 non-biodegradable and 4 biodegradable).

- **Included Polymers:**
  - *Non-Biodegradable:* PVC, PMMA, Teflon (PTFE), Nylon-6, Nylon-6,6, Polyester (PET), Phenol-formaldehyde resin (Bakelite), Urea-formaldehyde resin, Buna-N (NBR), Buna-S (SBR).
  - *Biodegradable:* PLA, PHBV, Nylon-2-nylon-6, PCL.
- **Features:**
  - Supports common **aliases** (e.g., searching `bakelite`, `ptfe`, `plexiglass`, or `pet`).
  - Displays classification, biodegradability status, monomers, important properties, and engineering applications.
  - Filterable listings for biodegradable, non-biodegradable, or all polymers.

---

### Assignment 5: Electronic Configuration & Periodic Properties
**File:** `Assignment 5.py`

Computes atomic structure and periodic properties for elements $Z = 1$ through $Z = 118$ using the Aufbau ($n + l$) principle.

- **Features:**
  - Outputs full spectroscopic configuration (with Unicode superscripts) and noble-gas core shorthand.
  - Highlights common **d-block exceptions** ($\text{Cr}, \text{Cu}, \text{Nb}, \text{Mo}, \text{Ru}, \text{Rh}, \text{Pd}, \text{Ag}, \text{Pt}, \text{Au}$).
  - Determines **period**, **block** ($s, p, d, f$), **valence electrons**, and **element classification** (representative, noble gas, transition, inner-transition).
  - Includes a quick-reference table of the **first 20 elements**.

---

### Assignment 6: Wavelength to Frequency & Wavenumber Converter
**File:** `Assignment 6.py`

Converts electromagnetic wavelength from micrometres ($\mu\text{m}$) into frequency and wavenumber using $c = 2.998 \times 10^8\text{ m/s}$:
$$\nu = \frac{c}{\lambda\text{ (m)}} \text{ (Hz)}, \qquad \bar{\nu} = \frac{1}{\lambda\text{ (cm)}} \text{ (cm}^{-1}\text{)}$$

- **Features:**
  - Input validation for positive numeric values.
  - Continuous loop for multiple conversions.

---

### Assignment 7: Beer–Lambert Law Calculator
**File:** `Assignment 7.py`

Calculates molar concentration from spectrophotometric measurements using the Beer–Lambert Law ($A = \varepsilon \cdot c \cdot l$):
$$c = \frac{A}{\varepsilon \cdot l}$$

- **Features:**
  - Robust input validation (allows $A = 0$; requires $\varepsilon > 0$ and $l > 0$).
  - Outputs concentration in scientific notation ($\text{mol/L}$).

---

### Assignment 8: IR Functional Group Identification
**File:** `Assignment 8.py`

A lookup tool for interpreting Infrared (IR) spectroscopy absorption peaks.

- **Features:**
  - Matches a user-supplied peak wavenumber ($\text{cm}^{-1}$) against **13 common functional group ranges** (e.g., $\text{O-H}$, $\text{N-H}$, $\text{C=O}$, $\text{C}\equiv\text{N}$, $\text{C-H}$, $\text{C-Cl}$).
  - Alerts the user when multiple functional group ranges overlap.
  - Includes a formatted reference table of all absorption ranges.