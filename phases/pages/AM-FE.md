# Am–Fe phases

> Am–Fe system: 7 phases (tier A 6, liquid 1); 6 stable in a calculated diagram in the ORCHID phase registry, with names, structure type when the stored evidence supports an assignment under the stated tier rules, calculated stability, verbatim TDB PHASE/CONSTITUENT statements and example references.

HTML: https://data.orchid-project.org/phases/pages/AM-FE.html · Markdown: https://data.orchid-project.org/phases/pages/AM-FE.md

7 phases (tier A 6, liquid 1); 6 stable in a calculated diagram. Structure types are assigned only when the stored evidence supports an assignment under the stated tier rules (tier A: standard phase name; tier B: unique Materials Project + OQMD on-hull match, DFT-supported; tier C: one structure stated by the assessment's crystallographic table, assessor-stated); other phases list candidates and are marked needs_review. Stability is from phase diagrams calculated with pycalphad from the SGTE binary collection (evidence class: model).

Data: [interactive registry](https://orchid-project.org/phases/?q=AM-FE) · [full JSON](https://data.orchid-project.org/phases/systems/AM-FE.json) · [Am–Fe system page](https://data.orchid-project.org/systems/AM-FE.html) · [Markdown](https://data.orchid-project.org/phases/pages/AM-FE.md) · [field reference](https://data.orchid-project.org/phases/SCHEMA.md)

Table: Phases of the Am–Fe system (7)

| Phase | Structure | Basis | Stability (calculated) | Literature values | TDB models |
|---|---|---|---|---:|---:|
| [AM6FE_D2C](#phase-am-fe-am6fe-d2c); _phase:am-fe:am6fe-d2c_ | MnU6 · D2_c · tI28 · I4/mcm (140) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1054.46 K, x(Fe) 0.14286–0.14286 | 0 | 1 |
| [AMFE2_C15](#phase-am-fe-amfe2-c15); _phase:am-fe:amfe2-c15_ | Cu2Mg · C15 · cF24 · Fd-3m (227) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1440.71 K, x(Fe) 0.66667–0.66667 | 0 | 1 |
| [BCC_A2](#phase-am-fe-bcc-a2); _phase:am-fe:bcc-a2_ | W · A2 · cI2 · Im-3m (229) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1811.92 K, x(Fe) 0–1 | 0 | 1 |
| [DHCP](#phase-am-fe-dhcp-a3); _phase:am-fe:dhcp-a3_ | alpha-La · A3' · hP4 · P6_3/mmc (194) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 300–1066.97 K, x(Fe) 0–0.00231 | 0 | 1 |
| [FCC_A1](#phase-am-fe-fcc-a1); _phase:am-fe:fcc-a1_ | Cu · A1 · cF4 · Fm-3m (225) | tier A: standard phase name | stable in 1 of 1 calculated diagram(s): 990.89–1805.07 K, x(Fe) 0–1 | 0 | 1 |
| [HCP_A3](#phase-am-fe-hcp-a3); _phase:am-fe:hcp-a3_ | Mg · A3 · hP2 · P6_3/mmc (194) | tier A: standard phase name | not stable in 1 calculated diagram(s) | 0 | 1 |
| [LIQUID](#phase-am-fe-liquid); _phase:am-fe:liquid_ | liquid | liquid | stable in 1 of 1 calculated diagram(s): 1000.31–2500 K, x(Fe) 0–1 | 0 | 1 |

## AM6FE_D2C (Am–Fe)

- Id: `phase:am-fe:am6fe-d2c`; status `assigned`
- Structure: MnU6 · D2_c · tI28 · I4/mcm (140); type `st:d2-c-mnu6-ti28`; tier A: standard phase name; confidence high
- Stoichiometry: Am 0.8571, Fe 0.1429
- Stability: stable in 1 of 1 calculated diagram(s): 300–1054.46 K, x(Fe) 0.14286–0.14286
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:am-fe:am6fe-d2c)

Names (2): _corpus: _corpus:phase:am-fe:am6fe-d2c  
_tdb: _tdb:AmFe-10Kur.tdb:AM6FE_D2C  


### TDB models of AM6FE_D2C (1): PHASE and CONSTITUENT statements as written

[AmFe-10Kur.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/AmFe-10Kur.tdb): AM6FE_D2C, type code %, sha256 `39bb9f6f1f01a33e…`

~~~~text
50: PHASE AM6FE_D2C % 2 6 1 !
51: CONST AM6FE_D2C : AM : FE : !
~~~~

## AMFE2_C15 (Am–Fe)

- Id: `phase:am-fe:amfe2-c15`; status `assigned`
- Structure: Cu2Mg · C15 · cF24 · Fd-3m (227); type `st:c15-cu2mg-cf24`; tier A: standard phase name; confidence high
- Stoichiometry: Am 0.3333, Fe 0.6667
- Stability: stable in 1 of 1 calculated diagram(s): 300–1440.71 K, x(Fe) 0.66667–0.66667
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:am-fe:amfe2-c15)

Names (2): _corpus: _corpus:phase:am-fe:amfe2-c15  
_tdb: _tdb:AmFe-10Kur.tdb:AMFE2_C15  


### TDB models of AMFE2_C15 (1): PHASE and CONSTITUENT statements as written

[AmFe-10Kur.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/AmFe-10Kur.tdb): AMFE2_C15, type code %, sha256 `39bb9f6f1f01a33e…`

~~~~text
55: PHASE AMFE2_C15 % 2 1 2 !
56: CONST AMFE2_C15 : AM : FE : !
~~~~

## BCC_A2 (Am–Fe)

- Id: `phase:am-fe:bcc-a2`; status `assigned`
- Structure: W · A2 · cI2 · Im-3m (229); type `st:a2-w-ci2`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–1811.92 K, x(Fe) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:am-fe:bcc-a2)

Names (2): _corpus: _corpus:phase:am-fe:bcc-a2  
_tdb: _tdb:AmFe-10Kur.tdb:BCC_A2  


### TDB models of BCC_A2 (1): PHASE and CONSTITUENT statements as written

[AmFe-10Kur.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/AmFe-10Kur.tdb): BCC_A2, type code %B, sha256 `39bb9f6f1f01a33e…`

~~~~text
35: PHASE BCC_A2 %B 2 1 3 !
36: CONST BCC_A2 : AM% FE% : VA : !
~~~~

## DHCP (Am–Fe)

- Id: `phase:am-fe:dhcp-a3`; status `assigned`
- Structure: alpha-La · A3' · hP4 · P6_3/mmc (194); type `st:a3-alpha-la-hp4`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 300–1066.97 K, x(Fe) 0–0.00231
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:am-fe:dhcp-a3)

Names (2): _corpus: _corpus:phase:am-fe:dhcp-a3  
_tdb: _tdb:AmFe-10Kur.tdb:DHCP  


### TDB models of DHCP (1): PHASE and CONSTITUENT statements as written

[AmFe-10Kur.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/AmFe-10Kur.tdb): DHCP, type code %, sha256 `39bb9f6f1f01a33e…`

~~~~text
45: PHASE DHCP % 1 1 !
46: CONST DHCP : AM% FE : !
~~~~

## FCC_A1 (Am–Fe)

- Id: `phase:am-fe:fcc-a1`; status `assigned`
- Structure: Cu · A1 · cF4 · Fm-3m (225); type `st:a1-cu-cf4`; tier A: standard phase name; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 990.89–1805.07 K, x(Fe) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:am-fe:fcc-a1)

Names (2): _corpus: _corpus:phase:am-fe:fcc-a1  
_tdb: _tdb:AmFe-10Kur.tdb:FCC_A1  


### TDB models of FCC_A1 (1): PHASE and CONSTITUENT statements as written

[AmFe-10Kur.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/AmFe-10Kur.tdb): FCC_A1, type code %A, sha256 `39bb9f6f1f01a33e…`

~~~~text
30: PHASE FCC_A1 %A 2 1 1 !
31: CONST FCC_A1 : AM% FE% : VA : !
~~~~

## HCP_A3 (Am–Fe)

- Id: `phase:am-fe:hcp-a3`; status `assigned`
- Structure: Mg · A3 · hP2 · P6_3/mmc (194); type `st:a3-mg-hp2`; tier A: standard phase name; confidence high
- Stability: not stable in 1 calculated diagram(s)
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:am-fe:hcp-a3)

Names (2): _corpus: _corpus:phase:am-fe:hcp-a3  
_tdb: _tdb:AmFe-10Kur.tdb:HCP_A3  


### TDB models of HCP_A3 (1): PHASE and CONSTITUENT statements as written

[AmFe-10Kur.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/AmFe-10Kur.tdb): HCP_A3, type code %A, sha256 `39bb9f6f1f01a33e…`

~~~~text
40: PHASE HCP_A3 %A 2 1 0.5 !
41: CONST HCP_A3 : AM FE : VA : !
~~~~

## LIQUID (Am–Fe)

- Id: `phase:am-fe:liquid`; status `assigned`
- Structure: liquid; type `st:liquid`; liquid; confidence high
- Stability: stable in 1 of 1 calculated diagram(s): 1000.31–2500 K, x(Fe) 0–1
- Literature: 0 values (0 accepted) from 0 papers
- Interactive: [phase registry entry](https://orchid-project.org/phases/#phase:am-fe:liquid)

Names (2): _corpus: _corpus:phase:am-fe:liquid  
_tdb: _tdb:AmFe-10Kur.tdb:LIQUID  


### TDB models of LIQUID (1): PHASE and CONSTITUENT statements as written

[AmFe-10Kur.tdb](https://github.com/orchid-calphad/orchid-pipeline/blob/main/databases/sgte-binary/AmFe-10Kur.tdb): LIQUID, type code %, sha256 `39bb9f6f1f01a33e…`

~~~~text
25: PHASE LIQUID:L % 1 1 !
26: CONST LIQUID:L : AM FE : !
~~~~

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
