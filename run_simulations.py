"""
Master runner for the curated Forward Time-Travel Feasibility Study.
Executes all 4 self-contained simulations in sequence and regenerates figures/.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SIM_DIR = ROOT / "simulations"

SCRIPTS = [
    ("01. Solid-State Relativistic Nanodiamond Ring", "01_nanodiamond_relativistic_ring.py"),
    ("02. TORPOR-PLIN Brain Vitrification Optimizer", "02_torpor_plin_brain_vitrification.py"),
    ("03. Cryo-Storage, 40K Washout & Lunar Vault Stress Tests", "03_cryo_lunar_vault_stress_test.py"),
    ("04. Red-Team Audit: Kerr Lyapunov Black Hole Vault", "04_kerr_lyapunov_redteam_audit.py"),
]


def main() -> int:
    for label, fname in SCRIPTS:
        script_path = SIM_DIR / fname
        print("\n" + "=" * 92)
        print(f"RUNNING: {label} ({fname})")
        print("=" * 92)
        result = subprocess.run([sys.executable, str(script_path)], cwd=str(ROOT))
        if result.returncode != 0:
            print(f"[ERROR] {fname} exited with code {result.returncode}")
            return result.returncode
    print("\n" + "=" * 92)
    print(f"ALL 4 CURATED SIMULATIONS COMPLETED SUCCESSFULLY. Figures saved to: {ROOT / 'figures'}")
    print("=" * 92)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
