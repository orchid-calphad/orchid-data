# Cd–Ga phases

> Cd–Ga system: 5 phases (tier A 4, liquid 1); 3 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/CD-GA.html · Markdown: https://data.orchid-project.org/phases/pages/CD-GA.md

5 phases (tier A 4, liquid 1); 3 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=CD-GA) · [full JSON](https://data.orchid-project.org/phases/systems/CD-GA.json) · [Cd–Ga system page](https://data.orchid-project.org/systems/CD-GA.html) · [Markdown](https://data.orchid-project.org/phases/pages/CD-GA.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Cd–Ga system (5)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [ORTHORHOMBIC_A11](#phase-cd-ga-a11-orthorhombic); _phase:cd-ga:a11-orthorhombic_ | alpha-Ga · A11 · oC8 · Cmce (64) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–302.91 K, x(Ga) 1–1 | 0 | 1 |
| [BCC_A2](#phase-cd-ga-bcc-a2); _phase:cd-ga:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [FCC_A1](#phase-cd-ga-fcc-a1); _phase:cd-ga:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [HCP_A3](#phase-cd-ga-hcp-a3); _phase:cd-ga:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–594.22 K, x(Ga) 0–3e-05 | 0 | 1 |
| [LIQUID](#phase-cd-ga-liquid); _phase:cd-ga:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 302.04–2500 K, x(Ga) 0–1 | 4 | 1 |

## ORTHORHOMBIC_A11 (Cd–Ga)

- Id: `phase:cd-ga:a11-orthorhombic`; status `assigned`
- Structure: alpha-Ga · A11 · oC8 · Cmce (64); type `st:a11-alpha-ga-oc8`; tier A: standard phase name; confidence high
- Stoichiometry: Ga 1.0000
- Stability: stable in 1 of 1 calculated diagram(s): 300–302.91 K, x(Ga) 1–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cd-ga:a11-orthorhombic)

Names (2): _corpus: _corpus:phase:cd-ga:a11-orthorhombic  
_tdb: _tdb:CdGa-93Zak-LB.tdb:ORTHORHOMBIC_A11  


### TDB models of ORTHORHOMBIC_A11 (1): PHASE and CONSTITUENT statements as written

[CdGa-93Zak-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CdGa-93Zak-LB.tdb): ORTHORHOMBIC_A11, type code %, sha256 `cbc5d29057993dca…`

~~~~text
47: PHASE ORTHORHOMBIC_A11 % 1 1 !
48: CONST ORTHORHOMBIC_A11 : GA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF02667807](https://doi.org/10.1007/BF02667807) W. Zakulski, Z. Moser, K. Rzyman, H.L. Lukas, S.G. Fries, M. Sukiennik, R. Kaczmarczyk, R. Castanet, J. Phase Equilib., 14, 184-96(1993).  
_assessment that models this phase_

## BCC_A2 (Cd–Ga)

- Id: `phase:cd-ga:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cd-ga:bcc-a2)

Names (2): _corpus: _corpus:phase:cd-ga:bcc-a2  
_tdb: _tdb:CdGa-93Zak-LB.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[CdGa-93Zak-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CdGa-93Zak-LB.tdb): BCC_A2, type code %B, sha256 `cbc5d29057993dca…`

~~~~text
37: PHASE BCC_A2 %B 2 1 3 !
38: CONST BCC_A2 : CD GA : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF02667807](https://doi.org/10.1007/BF02667807) W. Zakulski, Z. Moser, K. Rzyman, H.L. Lukas, S.G. Fries, M. Sukiennik, R. Kaczmarczyk, R. Castanet, J. Phase Equilib., 14, 184-96(1993).  
_assessment that models this phase_

## FCC_A1 (Cd–Ga)

- Id: `phase:cd-ga:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cd-ga:fcc-a1)

Names (2): _corpus: _corpus:phase:cd-ga:fcc-a1  
_tdb: _tdb:CdGa-93Zak-LB.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[CdGa-93Zak-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CdGa-93Zak-LB.tdb): FCC_A1, type code %A, sha256 `cbc5d29057993dca…`

~~~~text
32: PHASE FCC_A1 %A 2 1 1 !
33: CONST FCC_A1 : CD GA : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF02667807](https://doi.org/10.1007/BF02667807) W. Zakulski, Z. Moser, K. Rzyman, H.L. Lukas, S.G. Fries, M. Sukiennik, R. Kaczmarczyk, R. Castanet, J. Phase Equilib., 14, 184-96(1993).  
_assessment that models this phase_

## HCP_A3 (Cd–Ga)

- Id: `phase:cd-ga:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–594.22 K, x(Ga) 0–3e-05
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cd-ga:hcp-a3)

Names (2): _corpus: _corpus:phase:cd-ga:hcp-a3  
_tdb: _tdb:CdGa-93Zak-LB.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[CdGa-93Zak-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CdGa-93Zak-LB.tdb): HCP_A3, type code %A, sha256 `cbc5d29057993dca…`

~~~~text
42: PHASE HCP_A3 %A 2 1 0.5 !
43: CONST HCP_A3 : CD% GA : VA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF02667807](https://doi.org/10.1007/BF02667807) W. Zakulski, Z. Moser, K. Rzyman, H.L. Lukas, S.G. Fries, M. Sukiennik, R. Kaczmarczyk, R. Castanet, J. Phase Equilib., 14, 184-96(1993).  
_assessment that models this phase_

## LIQUID (Cd–Ga)

- Id: `phase:cd-ga:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 302.04–2500 K, x(Ga) 0–1
- Literature: 4 values (4 accepted) from 1 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:cd-ga:liquid)

Names (3): _corpus: _corpus:phase:cd-ga:liquid  
_paper: _paper:10.1007/bf02667807:liquid  
_tdb: _tdb:CdGa-93Zak-LB.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[CdGa-93Zak-LB.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/CdGa-93Zak-LB.tdb): LIQUID, type code %, sha256 `cbc5d29057993dca…`

~~~~text
27: PHASE LIQUID:L % 1 1 !
28: CONST LIQUID:L : CD GA : !
~~~~

Example references (1 of 1; assessments first): 

- [doi:10.1007/BF02667807](https://doi.org/10.1007/BF02667807) W. Zakulski, Z. Moser, K. Rzyman, H.L. Lukas, S.G. Fries, M. Sukiennik, R. Kaczmarczyk, R. Castanet, J. Phase Equilib., 14, 184-96(1993).  
_assessment that models this phase; reports values for this phase_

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
