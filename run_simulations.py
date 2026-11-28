"""
Master runner for the curated Forward Time-Travel Feasibility Study.
Executes all 6 self-contained simulations in sequence and regenerates figures/.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SIM_DIR = ROOT / "simulations"

SCRIPTS = [
    ("01. Solid-State Relativistic Nanodiamond Ring (Limits Audit)", "01_nanodiamond_relativistic_ring.py"),
    ("02. TORPOR-PLIN High-Pressure Brain Vitrification Hypothesis", "02_torpor_plin_brain_vitrification.py"),
    ("03. Cryo-Storage, 40K Washout & Passive Lunar Vault", "03_cryo_lunar_vault_stress_test.py"),
    ("04. Red-Team Falsification: Kerr Lyapunov Black Hole Vault", "04_kerr_lyapunov_redteam_audit.py"),
    ("05. Drop-In 2026 Existing LHC Nuclear Clock (208Pb81+ & 229Th89+)", "05_lhc_dropin_nuclear_clock.py"),
    ("06. Real-World Bio Scaling: Zero-Pressure PNAS 2026 V3 & Nature Aging 2025 Torpor", "06_realworld_bio_scaling_v3_and_torpor.py"),
]


def main() -> int:
    for label, fname in SCRIPTS:
        script_path = SIM_DIR / fname
        print("\n" + "=" * 96)
        print(f"RUNNING: {label} ({fname})")
        print("=" * 96)
        result = subprocess.run([sys.executable, str(script_path)], cwd=str(ROOT))
        if result.returncode != 0:
            print(f"[ERROR] {fname} exited with code {result.returncode}")
            return result.returncode
    print("\n" + "=" * 96)
    print(f"ALL 6 CURATED SIMULATIONS COMPLETED SUCCESSFULLY. Figures saved to: {ROOT / 'figures'}")
    print("=" * 96)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
