C = 2.998e8  # speed of light in m/s


def convert(wavelength_um):
    wavelength_m = wavelength_um * 1e-6        # micrometres -> metres
    wavelength_cm = wavelength_um * 1e-4       # micrometres -> centimetres

    frequency_hz = C / wavelength_m            # v = c / lambda   (Hz)
    wavenumber_cm = 1 / wavelength_cm          # v_bar = 1/lambda (cm^-1)
    return frequency_hz, wavenumber_cm


def main():
    print("=== Wavelength to Frequency & Wavenumber Converter ===")
    while True:
        raw = input("\nEnter wavelength in micrometres (um): ").strip()
        try:
            wavelength = float(raw)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if wavelength <= 0:
            print("Wavelength must be greater than zero.")
            continue

        frequency, wavenumber = convert(wavelength)
        print(f"\nWavelength  : {wavelength} um")
        print(f"Frequency   : {frequency:.4e} Hz")
        print(f"Wavenumber  : {wavenumber:.2f} cm^-1")

        again = input("\nConvert another value? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you. Exiting program.")
            break


if __name__ == "__main__":
    main()