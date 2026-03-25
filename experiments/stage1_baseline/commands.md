# Stage 1 Baseline Commands

## Attempt 2 (completed): environment + Vina smoke test

```bash
# verify tools
which vina
which autodock_vina
which gmx
python3 -m pip --version

# copy packaged Vina test data into Stage1 workspace
cp /usr/share/doc/autodock-vina/test-data/protein.pdbqt.gz .
cp /usr/share/doc/autodock-vina/test-data/ligand.pdbqt .
cp /usr/share/doc/autodock-vina/test-data/conf.txt .
gzip -dk protein.pdbqt.gz

# run docking
vina --config conf.txt
```

Observed best affinity: `-10.54 kcal/mol`.

---

## Next target runs (Attempt 3+)

> Fill receptor/ligand/search-box placeholders once target TLR4/glycan assets are finalized.

### S1-R01 AutoDock Vina (main system)

```bash
vina \
  --receptor <main_receptor.pdbqt> \
  --ligand <main_glycan.pdbqt> \
  --center_x <x> --center_y <y> --center_z <z> \
  --size_x <sx> --size_y <sy> --size_z <sz> \
  --exhaustiveness 8 \
  --num_modes 20 \
  --out s1r01_main_vina_out.pdbqt
```

### S1-R02 Vina-Carb equivalent run (if dedicated config/scoring wrapper is available)

```bash
# placeholder: replace with the exact Vina-Carb invocation used in your environment
<vina_carb_command> --config <vina_carb_main.conf> --out s1r02_main_vinacarb_out.pdbqt
```

### S1-R03 Docking + unguided MD (main system)

```bash
# placeholder GROMACS flow (align with your force-field/system prep scripts)
gmx grompp -f <md.mdp> -c <start.gro> -p <topol.top> -o s1r03_main_md.tpr
gmx mdrun -deffnm s1r03_main_md
```

Record all outputs in:
- `trajectory.md` (attempt narrative)
- `../run-matrix.md` (run-level checkbox progress)
