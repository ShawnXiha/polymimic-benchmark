# Citation Guide for Polysaccharide-Inspired Generation Paper

This document maps the bibliography entries in `references.bib` to recommended paper sections, with reasoning for placement.

---

## INTRODUCTION

### Gap & Problem Framing (Why generation for glycans/polysaccharides is underexplored)

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@thomes2021glycowork` | glycowork Python package | Frame the glycan ML ecosystem - this is the dominant tool, but focused on prediction/representation, not generation |
| `@burkholz2021sweetnet` | SweetNet | Strong GNN baseline for glycan representation learning - shows representation capability but not generation |
| `@xu2024glycanml` | GlycanML benchmark | Show that while benchmarks exist for glycan prediction, generation benchmarks are missing |
| `@dellbianco2020materials` | Synthetic polysaccharides review | Establish the scientific motivation - synthetic polysaccharides are important but hard to design |
| `@ghadban2013glycopolymer` | Controlled radical polymerization | Show that experimental synthesis is complex and computational aid is needed |

### Related Work Positioning (What exists in adjacent spaces)

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@polykovskiy2020moses` | MOSES | Standard molecular generation benchmark - shows maturity of small-molecule benchmarks |
| `@brown2019guacamol` | GuacaMol | Another standard benchmark - reinforce the benchmark gap |
| `@jin2018jtvae` | JT-VAE | Foundational graph generation method - needed to show graph-based generation is established |
| `@shi2020graphaf` | GraphAF | Flow-based molecular graph generation |
| `@you2018graphpolicy` | GCPN | RL-based molecular graph generation |
| `@olivecrona2017reinvent` | REINVENT | RL-based SMILES generation |
| `@mohanty2024polymerpipeline` | Polymer pipeline | Closest related work - polymer generation, but not polysaccharides specifically |
| `@schneider2024gbigsmiles` | G-BigSMILES | Polymer representation notation |
| `@jain2025polygen` | PolyGen | Most recent polymer generation - shows polymer gen is emerging |
| `@wang2025polyconf` | PolyConf | Polymer conformation generation |
| `@ohno2023smipoly` | SMiPoly | Polymer SMILES processing |

---

## METHOD

### Representation Layer

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@herget2008glycoct` | GlycoCT format | Primary format for canonical representation |
| `@tomono2019glycanformatconverter` | Format converter | Shows interoperability of glycan formats |
| `@thomes2021glycowork` | glycowork | glycan→graph conversion, multiple format support |
| `@burkholz2021sweetnet` | SweetNet | Graph representation for glycans |
| `@joeres2024gifflar` | GIFFLAR | Higher-order message passing for glycans |

### Generator Architecture (If using GNN-based approach)

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@liu2018constrainedvae` | Constrained Graph VAE | Foundation for constraint-aware graph generation |
| `@jin2018jtvae` | JT-VAE | Scaffold-based molecular graph generation |
| `@shi2020graphaf` | GraphAF | Autoregressive flow-based generation |
| `@vincent2023digress` | DiGress | Discrete diffusion for graphs |
| `@you2018graphpolicy` | GCPN | RL-guided graph generation |
| `@zhang2026graphgrpo` | Graph-GRPO | RL for graph flow models (if using) |

### Constraint Handling

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@liu2018constrainedvae` | Constrained VAE | Encoding constraints in latent space |
| `@jang2025birlnn` | BiRLNN | Bidirectional RL for constrained molecular design |
| `@liu2025cocograph` | CoCoGraph | Collaborative constrained diffusion |
| `@puri2025pure` | PURE | Unbiased representations for structure-constrained generation |

### Validator & Evaluation Design

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@rdkit2024` | RDKit | Core validity checking library |
| `@thomes2021glycowork` | glycowork | Glycan-specific motif checking |
| `@preuer2018fcd` | FCD metric | Distribution matching metric |
| `@polykovskiy2020moses` | MOSES | Validity/uniqueness/novelty metrics |
| `@brown2019guacamol` | GuacaMol | Distribution learning evaluation |
| `@degraaf2024molscore` | MolScore | Comprehensive scoring framework |
| `@grant2021benchmarking` | Benchmarking review | Discusses evaluation methodology gaps |

---

## EXPERIMENTS

### Baselines (explicit comparison)

| Citation | Reference | Where to cite |
|----------|-----------|---------------|
| `@polykovskiy2020moses` | MOSES | Implement as string-based baseline |
| `@brown2019guacamol` | GuacaMol | Distribution matching comparison |
| `@jin2018jtvae` | JT-VAE | Graph-based baseline |
| `@shi2020graphaf` | GraphAF | Autoregressive baseline |
| `@mohanty2024polymerpipeline` | Polymer pipeline | Polymer-focused comparison |
| `@schneider2024gbigsmiles` | G-BigSMILES | Polymer representation comparison |
| `@burkholz2021sweetnet` | SweetNet | Glycan-specific encoder baseline |
| `@joeres2024gifflar` | GIFFLAR | State-of-art glycan encoder |
| `@thomes2021glycowork` | glycowork | Retrieval/filtering baseline via glycan→graph |

### Metrics & Evaluation

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@polykovskiy2020moses` | MOSES | Validity, uniqueness, novelty metrics |
| `@brown2019guacamol` | GuacaMol | Distribution learning metrics |
| `@preuer2018fcd` | FCD | Fréchet distance metric |
| `@degraaf2024molscore` | MolScore | Extended evaluation metrics |
| `@xu2024glycanml` | GlycanML | Glycan-specific task metrics |
| `@grant2021benchmarking` | Review | Justify metric choices |
| `@gao2025molgenbench` | MolGenBench | Real-world applicability metrics |
| `@schneider2024drugpose` | DrugPose | 3D validity benchmark |
| `@arsovski2025graphbench` | GraphBench | Graph generation benchmarks |
| `@chen20243dfum` | 3D-FuM | Functional group evaluation |

### Dataset / Data Sources

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@thomes2021glycowork` | glycowork | ~50,500 unique glycans |
| `@xu2024glycanml` | GlycanML | Multi-task glycan datasets |
| `@herget2008glycoct` | GlycoCT | Format for data parsing |
| `@rdkit2024` | RDKit | Chemical validity checking |

---

## RELATED WORK

### Glycan ML (Representation & Prediction)

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@burkholz2021sweetnet` | SweetNet | Graph representation learning for glycans |
| `@joeres2024gifflar` | GIFFLAR | State-of-art glycan representation |
| `@xu2024glycanml` | GlycanML | Glycan ML benchmarks |
| `@thomes2021glycowork` | glycowork | Python ecosystem for glycans |
| `@lundstrom2024glycowork` | glycowork protocol | Protocol for biosynthetic networks |
| `@tanaka2025glycangt` | GlycanGT | Foundation model for glycans |
| `@bojar2021sweettalk` | SweetTalk | Language model for glycans |

### Molecular Generation

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@jin2018jtvae` | JT-VAE | Junction tree approach |
| `@shi2020graphaf` | GraphAF | Flow-based approach |
| `@vincent2023digress` | DiGress | Diffusion approach |
| `@you2018graphpolicy` | GCPN | RL approach |
| `@olivecrona2017reinvent` | REINVENT | SMILES-based RL |
| `@zhang2026graphgrpo` | Graph-GRPO | RL for flow models |
| `@jang2025birlnn` | BiRLNN | Bidirectional RL |
| `@liu2025cocograph` | CoCoGraph | Constrained diffusion |
| `@puri2025pure` | PURE | Structure-constrained generation |

### Benchmarks

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@polykovskiy2020moses` | MOSES | Small molecule generation benchmark |
| `@brown2019guacamol` | GuacaMol | Goal-directed generation benchmark |
| `@degraaf2024molscore` | MolScore | Comprehensive evaluation framework |
| `@xu2024glycanml` | GlycanML | Glycan ML benchmark |
| `@grant2021benchmarking` | Benchmarking review | Gap analysis |
| `@gao2025molgenbench` | MolGenBench | Real-world applicability |
| `@arsovski2025graphbench` | GraphBench | Graph benchmarks |

### Polymer Generation

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@mohanty2024polymerpipeline` | Polymer pipeline | Open-source polymer generation |
| `@schneider2024gbigsmiles` | G-BigSMILES | Polymer representation |
| `@jain2025polygen` | PolyGen | Atomic-level polymer generation |
| `@wang2025polyconf` | PolyConf | Polymer conformation |
| `@ohno2023smipoly` | SMiPoly | Polymer SMILES library |

### Polysaccharide Chemistry (Biological Context)

| Citation | Reference | Rationale |
|----------|-----------|-----------|
| `@dellbianco2020materials` | Materials review | Synthetic polysaccharides |
| `@ghadban2013glycopolymer` | Glycopolymer synthesis | Experimental methods |
| `@withers2021sequence` | Sequence control | Challenges in synthesis |
| `@yilmaz2025functional` | Functional glycopolymers | Current state of field |
| `@perrier2017raft` | RAFT polymerization | Controlled synthesis method |
| `@miura2016gag` | GAG mimetics | Specific application |
| `@williams2000betaglucan` | β-Glucan structure | Structure-SAR |
| `@brown2011dectin` | Dectin-1 biology | Biological function |
| `@kiessling2013multivalent` | Multivalency | Key concept |
| `@gabius2023multivalent` | Lectin interactions | Updated review |
| `@jiang2021nanomedicines` | Cancer applications | Biomedical motivation |
| `@astronomo2010vaccines` | Vaccine applications | Key application |
| `@graber2023glycovaccinology` | Glycovaccine design | Engineering perspective |
| `@wang2025glucans` | β-Glucan review | Current review |

---

## SUGGESTED MINIMAL CORE CITATIONS

For a paper with limited citation budget, prioritize:

### Introduction (5-7 citations)
1. `@thomes2021glycowork` - glycowork (Python ecosystem)
2. `@burkholz2021sweetnet` - SweetNet (representation learning)
3. `@xu2024glycanml` - GlycanML (benchmark gap)
4. `@polykovskiy2020moses` - MOSES (molecular benchmark maturity)
5. `@dellbianco2020materials` - Synthetic polysaccharides (motivation)
6. `@mohanty2024polymerpipeline` - Polymer generation (closest related)
7. `@ghadban2013glycopolymer` - Glycopolymer synthesis (experimental context)

### Method (4-6 citations)
1. `@herget2008glycoct` - GlycoCT (representation)
2. `@thomes2021glycowork` - glycowork (implementation)
3. `@liu2018constrainedvae` or `@jang2025birlnn` - Constrained generation
4. `@rdkit2024` or `@preuer2018fcd` - Validity/metrics

### Experiments (5-8 citations)
1. `@thomes2021glycowork` - Dataset
2. `@polykovskiy2020moses` or `@brown2019guacamol` - Baseline metrics
3. `@burkholz2021sweetnet` or `@joeres2024gifflar` - Glycan baselines
4. `@mohanty2024polymerpipeline` - Polymer baseline
5. `@xu2024glycanml` - Evaluation framework

### Related Work (10-15 citations)
1. `@burkholz2021sweetnet`, `@joeres2024gifflar`, `@xu2024glycanml` - Glycan ML
2. `@jin2018jtvae`, `@shi2020graphaf`, `@vincent2023digress` - Graph generation
3. `@polykovskiy2020moses`, `@brown2019guacamol`, `@degraaf2024molscore` - Benchmarks
4. `@mohanty2024polymerpipeline`, `@jain2025polygen`, `@schneider2024gbigsmiles` - Polymers
5. `@dellbianco2020materials`, `@ghadban2013glycopolymer`, `@withers2021sequence` - Chemistry

---

## KEY DIFFERENTIATORS TO EMPHASIZE

1. **Domain specificity**: glycowork/SweetNet focus on prediction, not generation
2. **Benchmark gap**: GlycanML benchmarks prediction, not generation
3. **Structural constraints**: Polymer methods don't handle branching constraints
4. **Unified evaluation**: No existing polysaccharide-specific generation benchmark

