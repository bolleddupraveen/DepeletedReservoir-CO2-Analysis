"""
ccs_storage_vr273q.py

Static CO2 storage calculator + Monte Carlo uncertainty + histogram.

Instructions:
1. Save this file in your project root (e.g. C:/Users/91807/IdeaProjects/untitled12/ccs_storage_vr273q.py).
   DO NOT save it inside any site-packages directory.
2. Run with the Python interpreter configured in IntelliJ.

Dependencies:
- numpy
- matplotlib

(If you already had numpy/matplotlib installed, this will run directly.
 If not, IntelliJ offers a quick way to install them into your virtualenv via the
 Project Interpreter settings — but that is the only external step.)
"""

import os
import sys


# Safety: prevent running script from inside site-packages
script_path = os.path.abspath(__file__)
if "site-packages" in script_path.replace("\\", "/"):
    print("ERROR: Your script is inside a site-packages folder.")
    print("Move the file to your project root (e.g., C:/Users/91807/IdeaProjects/untitled12/) and run again.")
    sys.exit(1)

try:
    import numpy as np
    import matplotlib.pyplot as plt
except Exception as e:
    print("Import error:", e)
    print("Make sure numpy and matplotlib are installed in your project interpreter.")
    print("In IntelliJ: File > Settings > Project > Python Interpreter, then install numpy, matplotlib.")
    sys.exit(1)


def deterministic_storage(A, h, phi, Sw, E, rho):
    PV = A * h * phi
    PV_eff = PV * (1 - Sw)
    PV_co2 = PV_eff * E
    mass_kg = PV_co2 * rho
    tco2 = mass_kg / 1000.0
    return PV, PV_eff, PV_co2, mass_kg, tco2


def monte_carlo_storage(n_samples,
                        A_mean, A_rel_unc,
                        h_mean, h_rel_unc,
                        phi_min, phi_max,
                        Sw_min, Sw_max,
                        E_min, E_max,
                        rho_min, rho_max,
                        seed=42):
    rng = np.random.default_rng(seed)
    A_samples = rng.uniform((1 - A_rel_unc) * A_mean, (1 + A_rel_unc) * A_mean, size=n_samples)
    h_samples = rng.uniform((1 - h_rel_unc) * h_mean, (1 + h_rel_unc) * h_mean, size=n_samples)
    phi_samples = rng.uniform(phi_min, phi_max, size=n_samples)
    Sw_samples = rng.uniform(Sw_min, Sw_max, size=n_samples)
    E_samples = rng.uniform(E_min, E_max, size=n_samples)
    rho_samples = rng.uniform(rho_min, rho_max, size=n_samples)

    PV = A_samples * h_samples * phi_samples
    PV_eff = PV * (1 - Sw_samples)
    PV_co2 = PV_eff * E_samples
    mass_kg = PV_co2 * rho_samples
    tco2 = mass_kg / 1000.0
    return tco2


def plot_histogram(tco2_samples, p10, p50, p90, filename='vr273q_co2_histogram.png'):
    data_kt = tco2_samples / 1e3  # kt
    plt.figure(figsize=(9, 4.5))
    plt.hist(data_kt, bins=120)
    plt.axvline(p10 / 1e3, linestyle='--', linewidth=1.2, label=f'P10 = {p10/1e6:.2f} Mt')
    plt.axvline(p50 / 1e3, linestyle='-', linewidth=1.4, label=f'P50 = {p50/1e6:.2f} Mt')
    plt.axvline(p90 / 1e3, linestyle='--', linewidth=1.2, label=f'P90 = {p90/1e6:.2f} Mt')
    plt.title("Monte Carlo distribution of static CO₂ storage (VR273_Q) — kilotonnes (kt)")
    plt.xlabel("Stored CO₂ (kt = 1,000 t)")
    plt.ylabel("Frequency")
    plt.legend()
    plt.tight_layout()
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Histogram saved to: {filename}")


def main():
    # Published-like VR273_Q base inputs
    A = 5.67e6     # m^2 (5.67 km^2)
    h = 9.3        # m
    phi = 0.34
    Sw = 0.20
    E = 0.05
    rho = 650.0    # kg/m3

    PV, PV_eff, PV_co2, mass_kg, tco2 = deterministic_storage(A, h, phi, Sw, E, rho)
    print("Deterministic base-case (published-like VR273_Q):")
    print(f"  PV (m3): {PV:.3e}")
    print(f"  Accessible PV for CO2 (m3): {PV_co2:.3e}")
    print(f"  Mass kg: {mass_kg:.3e}")
    print(f"  tCO2: {tco2:,.0f} t  ({tco2/1e6:.3f} MtCO2)\n")

    # Monte Carlo settings
    n_samples = 100_000
    A_rel_unc = 0.20   # +/-20% area uncertainty
    h_rel_unc = 0.10   # +/-10% thickness uncertainty
    phi_min, phi_max = 0.29, 0.37
    Sw_min, Sw_max = 0.18, 0.22
    E_min, E_max = 0.01, 0.08
    rho_min, rho_max = 600, 700

    samples = monte_carlo_storage(n_samples,
                                  A_mean=A, A_rel_unc=A_rel_unc,
                                  h_mean=h, h_rel_unc=h_rel_unc,
                                  phi_min=phi_min, phi_max=phi_max,
                                  Sw_min=Sw_min, Sw_max=Sw_max,
                                  E_min=E_min, E_max=E_max,
                                  rho_min=rho_min, rho_max=rho_max,
                                  seed=42)

    p10, p50, p90 = np.percentile(samples, [10, 50, 90])
    print("Monte Carlo percentiles:")
    print(f"  P10: {p10:,.0f} t  ({p10/1e6:.3f} MtCO2)")
    print(f"  P50: {p50:,.0f} t  ({p50/1e6:.3f} MtCO2)")
    print(f"  P90: {p90:,.0f} t  ({p90/1e6:.3f} MtCO2)\n")

    # Save histogram in same folder as script
    out_png = os.path.join(os.path.dirname(script_path), 'vr273q_co2_histogram.png')
    plot_histogram(samples, p10, p50, p90, filename=out_png)

    # Save summary text file (optional)
    summary = (
        f"Deterministic tCO2: {tco2:,.0f} t ({tco2/1e6:.3f} Mt)\n"
        f"P10: {p10:,.0f} t ({p10/1e6:.3f} Mt)\n"
        f"P50: {p50:,.0f} t ({p50/1e6:.3f} Mt)\n"
        f"P90: {p90:,.0f} t ({p90/1e6:.3f} Mt)\n"
    )
    summary_path = os.path.join(os.path.dirname(script_path), 'vr273q_storage_summary.txt')
    with open(summary_path, 'w') as fh:
        fh.write(summary)
    print(f"Summary written to: {summary_path}")


if __name__ == "__main__":
    main()
