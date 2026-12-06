#!/usr/bin/env python3
"""Run the finite exact certificates; no network, random sampling, or floats."""
from pathlib import Path
import subprocess
import sys

scripts=Path(__file__).resolve().parent
for name in ('cubic_kernels.py','verify_semisimple.py','verify_jordan.py',
             's_center_scheme.py','family_dimensions.py','tangent.py',
             'exceptional_collections.py','helix_algebra.py',
             'quantization.py','deformation_base.py',
             'poisson_surfaces.py','surface_pair.py','normal_divisor.py',
             'gamma_miniversal.py','elliptic_determinant.py',
             'half_anticanonical.py','sklyanin_trait.py','dp7_ou_type.py'):
    print(f'Running {name}',flush=True)
    subprocess.run([sys.executable,str(scripts/name)],check=True)
print('All finite certificates passed. The completeness proof is in the manuscript.',
      flush=True)
