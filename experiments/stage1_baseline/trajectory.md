# Stage Log: Stage 1 — Initial Implementation

## Stage Info

- **Pipeline**: Adaptive Polarizable Sampling for Cryptic Glycan–Receptor Binding Pose Discovery
- **Stage**: 1 (Initial Implementation)
- **Budget**: 20 attempts
- **Gate Condition**: Baseline metrics/protocol outputs within 2% of references (or practical reproducibility target for methods without canonical published numbers)
- **Start Date**: 2026-03-18

## Attempt Log

| # | Hypothesis | Code Changes | Configuration | Result | Analysis | Gate Met? |
|---|-----------|-------------|--------------|--------|----------|-----------|
| 1 | Environment and toolchain setup can reproduce baseline command execution without runtime errors. | No code changes; executed toolchain audit commands for required Stage 1 baselines. | Commands executed: `python3 --version`, `which python3`, `which vina`, `which gmx`, `which autodock_vina`, `python3 -m pip --version`. | Python3 available (`Python 3.12.3`, `/usr/bin/python3`). Missing required baseline executables: `vina` not found, `gmx` not found. Python packaging bootstrap missing: `No module named pip`. | Hypothesis refuted. We cannot yet run AutoDock Vina / GROMACS baselines because core executables are absent. Stage 1 remains blocked at environment setup sub-step; next attempt should bootstrap a local user-space environment and install/run at least one baseline toolchain end-to-end. | [ ] |
| 2 | After environment installation, at least one baseline docking pipeline can run end-to-end and produce ranked poses. | Added Stage1 baseline assets by copying packaged Vina test data into `experiments/stage1_baseline/`; no source-code edits. | Verified executables: `vina`, `autodock_vina`, `gmx`, `pip`. Ran `vina --config conf.txt` using packaged receptor/ligand and search box. | Successful docking run (AutoDock Vina v1.2.5) produced `out.pdbqt` with ranked modes; best affinity `-10.54 kcal/mol` (9 modes reported). | Hypothesis confirmed for executable-baseline readiness. We now have a runnable baseline toolchain and reproducible smoke-test output. Stage 1 gate is **partially** satisfied (runtime reproducibility achieved), but full gate is not met yet because target-system (TLR4/glycan) baseline reproduction is still pending. | [ ] |
| 3 | We can prepare receptor/ligand inputs from scratch (raw structures) in this environment and run target-system baseline docking. | Installed user-space prep dependencies attempt: `meeko`, `biopython`, `pdb-tools`; attempted to install `rdkit` required by Meeko CLI; validated available binaries and package docs. | Commands: tool checks (`which vina/gmx/autodock_vina`), `sh /usr/share/doc/autodock-vina/run-unit-test` (PASS), `pip install --user --break-system-packages meeko biopython pdb-tools`, multiple `pip install rdkit` retries with extended timeouts. | Meeko receptor/ligand prep scripts present but fail due missing `rdkit`; repeated `rdkit` wheel download timed out. No raw-structure→PDBQT conversion completed yet; therefore no new target-system docking run executed in this attempt. | Hypothesis refuted due dependency bottleneck (rdkit install timeout + no sudo for system package install). Environment can run Vina/GROMACS, but scratch preparation pipeline for target-system PDBQT is blocked. Next attempt should use one of: (a) user-provided prebuilt PDBQT files, (b) stable mirror/manual wheel for rdkit, or (c) an alternative installed preparation toolchain. | [ ] |

## Gate Assessment

- **Gate condition**: Reproducible baseline setup with reference-level performance/protocol parity
- **Current best result**: N/A
- **Met?**: [ ] Yes / [ ] No
- **If not met**: [ ] Continue (attempts remaining) / [ ] Load experiment-craft / [ ] Escalate to evo-memory

## Key Observations

- Host has basic shell/network tooling (`git`, `curl`, `wget`) and Python3, but no scientific docking/MD executables.
- Baseline entrypoints required by run matrix (Vina / GROMACS) are currently unavailable.
- Python lacks `pip`, so standard Python-package installation path is also blocked.
- Post-installation check confirms `vina`/`autodock_vina`/`gmx` and `pip` are now available.
- Packaged Vina test configuration runs successfully and generates docking outputs in Stage1 workspace.
- `mk_prepare_receptor.py` and `mk_prepare_ligand.py` are installed but currently non-runnable because `rdkit` is unavailable.
- Non-interactive sudo is unavailable, so system package route (`python3-rdkit` / `python3-venv`) cannot be used directly.

## Lessons Learned

- Baseline reproducibility risk is currently **infrastructure**, not method-level mismatch.
- Installing/activating a reproducible user-space environment is mandatory before any Stage 1 metric checks.
- [Reusable] Always run a minimal executable audit before baseline runs to avoid wasting budget on non-runnable attempts.
- [Reusable] Use packaged tool test-data as a smoke test before moving to domain-specific systems; this isolates environment failures from scientific setup issues.
- [Reusable] For scratch docking prep, verify conversion-tool dependencies (especially RDKit) before committing to full target-system pipeline.

## Next Stage Preparation

- [ ] Gate condition verified
- [ ] Results documented and saved to `/experiments/stage1_baseline/`
- [ ] Trajectory log completed
- [ ] Key artifacts ready for next stage
