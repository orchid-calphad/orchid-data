# Dy–H phases

> Dy–H system: 5 phases (tier A 1, liquid 1, gas 1, needs_review 1, interstitial_fcc_a1_compound 1); 5 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/DY-H.html · Markdown: https://data.orchid-project.org/phases/pages/DY-H.md

5 phases (tier A 1, liquid 1, gas 1, needs_review 1, interstitial_fcc_a1_compound 1); 5 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=DY-H) · [full JSON](https://data.orchid-project.org/phases/systems/DY-H.json) · [Dy–H system page](https://data.orchid-project.org/systems/DY-H.html) · [Markdown](https://data.orchid-project.org/phases/pages/DY-H.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Dy–H system (5)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [BCC_A2](#phase-dy-h-bcc-a2); _phase:dy-h:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 1407.9–1685.26 K, x(H) 0–9e-05 | 0 | 1 |
| [FCC_A1](#phase-dy-h-fcc-a1); _phase:dy-h:fcc-a1_ | CaF2 · C1 · cF12 · Fm-3m (225) | assigned | stable in 1 of 1 calculated diagram(s): 300–1563.07 K, x(H) 0.51095–0.68918 | 0 | 1 |
| [GAS](#phase-dy-h-gas); _phase:dy-h:gas_ | gas | gas | stable in 1 of 1 calculated diagram(s): 300–2500 K, x(H) 1–1 | 2 | 1 |
| [HCP_A3](#phase-dy-h-hcp-a3); _phase:dy-h:hcp-a3_ |  | needs_review | stable in 1 of 1 calculated diagram(s): 300–2048.53 K, x(H) 0–0.75 | 1 | 1 |
| [LIQUID](#phase-dy-h-liquid); _phase:dy-h:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 1685.26–2500 K, x(H) 0–0.00509 | 0 | 1 |

## BCC_A2 (Dy–H)

- Id: `phase:dy-h:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1407.9–1685.26 K, x(H) 0–9e-05
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-h:bcc-a2)

Names (2): _corpus: _corpus:phase:dy-h:bcc-a2  
_tdb: _tdb:DyH-17Fu.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[DyH-17Fu.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyH-17Fu.tdb): BCC_A2, type code %B, sha256 `ea03b6bab2ca6e27…`

~~~~text
44: PHASE BCC_A2 %B 2 1 1 !
45: CONST BCC_A2 : DY : H VA% : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jallcom.2016.11.182](https://doi.org/10.1016/j.jallcom.2016.11.182) Kai Fu, Guoling Li, Jigang Li, Yang Liu, Wenhuai Tian, Xingguo Li, Experimental study and thermodynamic assessment of the dysprosium-hydrogen binary system, Journal of Alloys and Compounds 696, 60-66 (2017).  
_assessment that models this phase_

## FCC_A1 (Dy–H)

- Id: `phase:dy-h:fcc-a1`; status `assigned`
- Structure: CaF2 · C1 · cF12 · Fm-3m (225); type `st:c1-caf2-cf12`; interstitial_fcc_a1_compound; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–1563.07 K, x(H) 0.51095–0.68918
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-h:fcc-a1)

Names (2): _corpus: _corpus:phase:dy-h:fcc-a1  
_tdb: _tdb:DyH-17Fu.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[DyH-17Fu.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyH-17Fu.tdb): FCC_A1, type code %A, sha256 `ea03b6bab2ca6e27…`

~~~~text
39: PHASE FCC_A1 %A 3 1 1 2 !
40: CONST FCC_A1 : DY : H VA : H VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jallcom.2016.11.182](https://doi.org/10.1016/j.jallcom.2016.11.182) Kai Fu, Guoling Li, Jigang Li, Yang Liu, Wenhuai Tian, Xingguo Li, Experimental study and thermodynamic assessment of the dysprosium-hydrogen binary system, Journal of Alloys and Compounds 696, 60-66 (2017).  
_assessment that models this phase_

## GAS (Dy–H)

- Id: `phase:dy-h:gas`; status `assigned`
- Structure: gas; type `st:gas`; gas; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–2500 K, x(H) 1–1
- Literature: 2 values (2 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-h:gas)

Names (3): _corpus: _corpus:phase:dy-h:gas  
_paper: _paper:10.1016/j.jallcom.2016.11.182:Gas(H2)  
_tdb: _tdb:DyH-17Fu.tdb:GAS  


### TDB models of GAS (1): PHASE and CONSTITUENT statements as written

[DyH-17Fu.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyH-17Fu.tdb): GAS, type code %, sha256 `ea03b6bab2ca6e27…`

~~~~text
53: PHASE GAS:G % 1 1 !
54: CONST GAS:G : H H2 : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jallcom.2016.11.182](https://doi.org/10.1016/j.jallcom.2016.11.182) Kai Fu, Guoling Li, Jigang Li, Yang Liu, Wenhuai Tian, Xingguo Li, Experimental study and thermodynamic assessment of the dysprosium-hydrogen binary system, Journal of Alloys and Compounds 696, 60-66 (2017).  
_assessment that models this phase; reports values for this phase_

## HCP_A3 (Dy–H)

- Id: `phase:dy-h:hcp-a3`; status `needs_review`
- No structure assigned. Why: assessment_declared_blocked_by:sgte_mmc2_row_disagrees_with_name; sgte_mmc2_row_disagrees_with_name:HCP_A3
- Candidate (dft_mp): Fm-3m (225) — on-hull MP DyH2 at x(H)=0.6667
- Candidate (dft_mp): P-3c1 (165) — on-hull MP DyH3 at x(H)=0.7500
- Candidate (dft_oqmd): Fm-3m (225) — on-hull OQMD Dy1 H2 at x(H)=0.6667
- Candidate (dft_oqmd): P-3c1 (165) — on-hull OQMD Dy1 H3 at x(H)=0.7500
- Candidate (literature_printed): HoH3 · hP24 — printed with a label mapped to this phase
- Candidate (name_token): Mg · A3 · hP2 · P6_3/mmc (194) — Strukturbericht/word 'A3' in the TDB name
- Candidate (sgte_mmc2): HoH3 · hP24 · P-3c1 (165) — Hallstedt 2025 mmc2 row for HCP_A3: DyH3, ErH3, GdH3, YH3
- Stability: stable in 1 of 1 calculated diagram(s): 300–2048.53 K, x(H) 0–0.75
- Literature: 1 values (1 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-h:hcp-a3)

Names (3): _corpus: _corpus:phase:dy-h:hcp-a3  
_paper: _paper:10.1016/j.jallcom.2016.11.182:Hcp(Dy)  
_tdb: _tdb:DyH-17Fu.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[DyH-17Fu.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyH-17Fu.tdb): HCP_A3, type code %A, sha256 `ea03b6bab2ca6e27…`

~~~~text
50: PHASE HCP_A3 %A 3 1 1 2 !
51: CONST HCP_A3 : DY : H VA : H VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jallcom.2016.11.182](https://doi.org/10.1016/j.jallcom.2016.11.182) Kai Fu, Guoling Li, Jigang Li, Yang Liu, Wenhuai Tian, Xingguo Li, Experimental study and thermodynamic assessment of the dysprosium-hydrogen binary system, Journal of Alloys and Compounds 696, 60-66 (2017).  
_assessment that models this phase; reports values for this phase_

## LIQUID (Dy–H)

- Id: `phase:dy-h:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1685.26–2500 K, x(H) 0–0.00509
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:dy-h:liquid)

Names (2): _corpus: _corpus:phase:dy-h:liquid  
_tdb: _tdb:DyH-17Fu.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[DyH-17Fu.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/DyH-17Fu.tdb): LIQUID, type code %, sha256 `ea03b6bab2ca6e27…`

~~~~text
34: PHASE LIQUID:L % 1 1 !
35: CONST LIQUID:L : DY H : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1016/j.jallcom.2016.11.182](https://doi.org/10.1016/j.jallcom.2016.11.182) Kai Fu, Guoling Li, Jigang Li, Yang Liu, Wenhuai Tian, Xingguo Li, Experimental study and thermodynamic assessment of the dysprosium-hydrogen binary system, Journal of Alloys and Compounds 696, 60-66 (2017).  
_assessment that models this phase_

## Please cite

- R. Arróyave, J. Saal, D. Shin, ORCHID-Registry: phase registry of binary systems (version 2026.10.1; Version 1, machine-extracted), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-phase-registry
- R. Arróyave, J. Saal, D. Shin, ORCHID data: umbrella record of the ORCHID datasets (version 2026.10.1; Version 1, machine-extracted), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-orchid-data

Also cite B. Hallstedt, The SGTE collection of binary datasets, Calphad 89 (2025) 102833, https://doi.org/10.1016/j.calphad.2025.102833 (CC BY 4.0), and the original assessment named in each file; A. Jain et al., The Materials Project: A materials genome approach to accelerating materials innovation, APL Materials 1 (2013) 011002, https://doi.org/10.1063/1.4812323 (CC BY 4.0); J. E. Saal et al., JOM 65 (2013) 1501, https://doi.org/10.1007/s11837-013-0755-4 and S. Kirklin et al., npj Comput. Mater. 1 (2015) 15010, https://doi.org/10.1038/npjcompumats.2015.10 (CC BY 4.0); the original source of every value you use (paper_citation / paper_doi, and cited_dois for values the paper cites from earlier work).

Version 1, machine-extracted: values were read by language-model readers constrained to quote their source and checked automatically, and the release was then audited on the printed pages by adversarial audits, an independent second review of fit-facing records and a preliminary human review of a frozen sample. Flags such as accepted and ESPEI-ready record screening results, not certification; known issues are listed in the release notes.

```bibtex
@misc{orchid_phase_registry_2026,
  author    = {Arr{\'o}yave, Raymundo and Saal, James and Shin, Dongwon},
  title     = {{ORCHID-Registry: phase registry of binary systems}},
  version   = {2026.10.1},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.PENDING-phase-registry},
  url       = {https://doi.org/10.5281/zenodo.PENDING-phase-registry},
  note      = {Version 1, machine-extracted}
}

@misc{orchid_data_2026,
  author    = {Arr{\'o}yave, Raymundo and Saal, James and Shin, Dongwon},
  title     = {{ORCHID data: umbrella record of the ORCHID datasets}},
  version   = {2026.10.1},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.PENDING-orchid-data},
  url       = {https://doi.org/10.5281/zenodo.PENDING-orchid-data},
  note      = {Version 1, machine-extracted}
}
```

---

Derived data CC BY 4.0 ([licence](https://creativecommons.org/licenses/by/4.0/)): cite the ORCHID phase registry and the sources named on the page (TDB assessments, Hallstedt 2025, Materials Project, OQMD). TDB statements are quoted as written; parameter expressions are not reproduced. Field reference: [SCHEMA.md](https://data.orchid-project.org/phases/SCHEMA.md). Machine-readable guide: [llms.txt](https://data.orchid-project.org/llms.txt).
