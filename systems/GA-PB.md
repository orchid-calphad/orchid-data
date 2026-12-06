# Ga–Pb system

> Ga–Pb system: 866 accepted literature values (heat capacity / entropy / enthalpy 717, phase transition 66, activity / EMF / Gibbs energy 36, mixing / partial 24) and 2 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/GA-PB.html · Markdown: https://data.orchid-project.org/systems/GA-PB.md

866 accepted literature values from 2 paper(s) (experimental 861, model 2, unspecified 3); 2 calculated phase diagram(s). 12 further extracted value(s) not accepted by the reader-agreement checks are only in the JSON/CSV.

Data: [JSON part 1](https://data.orchid-project.org/literature/systems/GA-PB.json) · [JSON part 2](https://data.orchid-project.org/literature/systems/GA-PB.part2.json) · [CSV](https://data.orchid-project.org/systems/GA-PB.csv) · [interactive explorer](https://orchid-project.org/data-explorer/#GA-PB) · [interactive phase diagram](https://orchid-project.org/phase-diagrams/#GA-PB/GaPb-91Ans-LB.json) · [phases (5)](https://data.orchid-project.org/phases/pages/GA-PB.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/GA-PB.html) · [Markdown](https://data.orchid-project.org/systems/GA-PB.md)

Table: Accepted values by evidence class

| Evidence class | Values |
|---|---:|
| experimental | 861 |
| model | 2 |
| unspecified | 3 |

Table: Accepted values by property group

| Property group | Values |
|---|---:|
| invariant reaction | 6 |
| phase transition | 66 |
| phase equilibrium | 17 |
| mixing / partial | 24 |
| heat capacity / entropy / enthalpy | 717 |
| activity / EMF / Gibbs energy | 36 |

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| GaPb-91Ans-LB.tdb | I. Ansara, F. Ajersch, J. Phase Equilib., 12, 73-77(1991). [doi:10.1007/BF02663678](https://doi.org/10.1007/BF02663678) | `b7c0fac2fcf8ff895c34fc094a30b933beae7ae2bcbd03d256ba445d6c12634a` | [viewer](https://orchid-project.org/phase-diagrams/#GA-PB/GaPb-91Ans-LB.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/GaPb-91Ans-LB.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/GaPb-91Ans-LB.json) |
| GaPb-96Mat.tdb | M. Mathon, J.M. Miane, P. Gaune, M. Gambino, J.P. Bros, J. Alloys Compd., 237, 155-64(1996). [doi:10.1016/0925-8388(95)02178-7](https://doi.org/10.1016/0925-8388%2895%2902178-7) | `7659e972abe1c767c0601445a89705d16df4a9544bed1ba640490621a98f142c` | [viewer](https://orchid-project.org/phase-diagrams/#GA-PB/GaPb-96Mat.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/GaPb-96Mat.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/GaPb-96Mat.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| GaPb-91Ans-LB.tdb | 585.78 | LIQUID (x(Pb) 0.01601) + LIQUID#2 (x(Pb) 0.96867) + FCC_A1 (x(Pb) 0.99791) |
| GaPb-91Ans-LB.tdb | 302.91 | ORTHORHOMBIC_A11 (x(Pb) 0) + LIQUID (x(Pb) 6.000e-5) + FCC_A1 (x(Pb) 0.99998) |
| GaPb-91Ans-LB.tdb | 302.91 | ORTHORHOMBIC_A11 (x(Pb) 0) + LIQUID (x(Pb) 5.000e-5) + FCC_A1 (x(Pb) 0.99998) |
| GaPb-96Mat.tdb | 583.81 | LIQUID (x(Pb) 0.02827) + LIQUID#2 (x(Pb) 0.96052) + FCC_A1 (x(Pb) 0.9955) |
| GaPb-96Mat.tdb | 302.89 | ORTHORHOMBIC_A11 (x(Pb) 0) + LIQUID (x(Pb) 1.700e-4) + FCC_A1 (x(Pb) 0.99993) |
| GaPb-96Mat.tdb | 302.89 | ORTHORHOMBIC_A11 (x(Pb) 0) + LIQUID (x(Pb) 1.700e-4) + FCC_A1 (x(Pb) 0.99993) |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/GA/GA-PB.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/GA/GA-PB.json) · [CALPHAD hull GaPb-91Ans-LB](https://data.orchid-project.org/hulls/calphad-sgte/GA/GA-PB--GaPb-91Ans-LB.json)

## Invariant reactions (literature)

Table: Invariant reactions reported in the literature for the Ga–Pb system (6)

| T (K) | Reaction / phases | Compositions (mole fraction) | Class | Source | Location | Quote |
|---:|---|---|---|---|---|---|
| 590.15 | monotectic: L2 -> L1 + (Pb) |  | experimental | [1] Ansara 1991; _cites Puschin 1932_ [doi](https://doi.org/10.1002/zaac.19322090318) | Table 2, p. 3, row 4; `ORC-KS2Q5YR5PY` |  |
| 586.15 | monotectic: L2 -> L1 + (Pb) | L2: Pb 0.945; L1: Pb 0.024 | unspecified | [1] Ansara 1991; _cites ref. 59Pre_ | Table 2, p. 3, row 6; `ORC-NEIYPWUDBS` |  |
| 585.75 | monotectic: L2 -> L1 + (Pb) | L2: Pb 0.969; L1: Pb 0.016; (Pb): Pb 0.998 | model | [1] Ansara 1991 | Table 2, p. 3, row 7; `ORC-H6ESXOZNZ4` |  |
| 584.15 | monotectic: L2 -> L1 + (Pb) | L2: Pb 0.958; (Pb): Pb 0.9952 | experimental | [1] Ansara 1991; _cites Greenwood 1959_ | Table 2, p. 3, row 5; `ORC-2AHURWIG6H` |  |
| 302.899 | eutectic: L -> Ga + Pb | L: Pb 0.001; Ga: Pb 0; Pb: Pb 1 | model | [1] Ansara 1991 | Table 2, p. 3, row 3; `ORC-NFZKNB77J3` |  |
| 302.85 | eutectic: L -> Ga + Pb | Ga: Pb 0; Pb: Pb 1 | experimental | [1] Ansara 1991; _cites Puschin 1932_ [doi](https://doi.org/10.1002/zaac.19322090318) | Table 2, p. 3, row 2; `ORC-BXB6JV7GRO` |  |

## Other properties

### Phase transition (66)

Table: Phase transition, Ga–Pb system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| Phase transition | 302.924 K | 302.924 | congruent melting: L -> Ga; _Ga: Pb 0_ | unspecified | [1] Ansara 1991; _cites ref. 1_ | Table 2, p. 3, row 1; `ORC-2RXXLRUSFF` |  |
| Phase transition | 473 K | 473 | Greenwood \[7\]; _alloy: Ga 9.000e-4, Pb 0.9991_ | experimental | [2] Mathon 1996; _cites Greenwood 1958_ | Table 5, p. 7, row 31; `ORC-DE2OOKNVWY` |  |
| Phase transition | 523 K | 523 | Greenwood \[7\]; _alloy: Ga 0.0019, Pb 0.9981_ | experimental | [2] Mathon 1996; _cites Greenwood 1958_ | Table 5, p. 7, row 30; `ORC-6SDV52GWVS` |  |
| Phase transition | 573 K | 573 | Greenwood \[7\]; _alloy: Ga 0.0042, Pb 0.9958_ | experimental | [2] Mathon 1996; _cites Greenwood 1958_ | Table 5, p. 7, row 27; `ORC-7SKOUI5NS5` |  |
| Phase transition | 576 K | 576 | Greenwood \[7\]; _alloy: Ga 0.0045, Pb 0.9955_ | experimental | [2] Mathon 1996; _cites Greenwood 1958_ | Table 5, p. 7, row 26; `ORC-S6GTFN4GJF` |  |
| Phase transition | 584 K | 584 | Greenwood \[7\]; _alloy: Ga 0.042, Pb 0.958_ | experimental | [2] Mathon 1996; _cites Greenwood 1958_ | Table 5, p. 7, row 22; `ORC-L3YNQIUDDC` |  |
| Phase transition | 584 K | 584 | Greenwood \[7\]; _alloy: Ga 0.0048, Pb 0.9952_ | experimental | [2] Mathon 1996; _cites Greenwood 1958_ | Table 5, p. 7, row 25; `ORC-YXEJFFLD5F` |  |
| Phase transition | 586 K | 586 | Greenwood \[7\]; _alloy: Ga 0.0042, Pb 0.9958_ | experimental | [2] Mathon 1996; _cites Greenwood 1958_ | Table 5, p. 7, row 28; `ORC-MC5DQDV3BC` |  |
| Phase transition | 586 K | 586 | Predel \[8\]; _alloy: Ga 0.055, Pb 0.945_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 65; `ORC-K6M2IJEERF` |  |
| Phase transition | 586 K | 586 | Predel \[8\]; _alloy: Ga 0.976, Pb 0.024_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 48; `ORC-ONWYHTBS6K` |  |
| Phase transition | 591 K | 591 | Greenwood \[7\]; _alloy: Ga 0.022, Pb 0.978_ | experimental | [2] Mathon 1996; _cites Greenwood 1958_ | Table 5, p. 7, row 23; `ORC-3IYEGQSEV3` |  |
| Phase transition | 593 K | 593 | Predel \[8\]; _alloy: Ga 0.06, Pb 0.94_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 64; `ORC-3P7QOJ2SA7` |  |
| Phase transition | 593 K | 593 | Predel \[8\]; _alloy: Ga 0.98, Pb 0.02_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 49; `ORC-TRCUK4VJVH` |  |
| Phase transition | 594 K | 594 | Greenwood \[7\]; _alloy: Ga 0.0023, Pb 0.9977_ | experimental | [2] Mathon 1996; _cites Greenwood 1958_ | Table 5, p. 7, row 29; `ORC-A2BM7ROODI` |  |
| Phase transition | 594 K | 594 | Puschin et al. \[4\]; _alloy: Ga 0.08, Pb 0.92_ | experimental | [2] Mathon 1996; _cites Puschin 1932_ [doi](https://doi.org/10.1002/zaac.19322090318) | Table 5, p. 7, row 2; `ORC-ODPZHJ6GEH` |  |
| Phase transition | 597 K | 597 | Greenwood \[7\]; _alloy: Ga 0.01, Pb 0.99_ | experimental | [2] Mathon 1996; _cites Greenwood 1958_ | Table 5, p. 7, row 24; `ORC-A2PJ3GGJ2B` |  |
| Phase transition | 597.5 K | 597.5 | Puschin et al. \[4\]; _alloy: Ga 0.03, Pb 0.97_ | experimental | [2] Mathon 1996; _cites Puschin 1932_ [doi](https://doi.org/10.1002/zaac.19322090318) | Table 5, p. 7, row 3; `ORC-DKBPZQ6MMI` |  |
| Phase transition | 600.652 K | 600.652 | congruent melting: L -> Pb; _Pb: Pb 1_ | unspecified | [1] Ansara 1991; _cites ref. 1_ | Table 2, p. 3, row 8; `ORC-PG76G7FVQW` |  |
| Phase transition | 633 K | 633 | Predel \[8\]; _alloy: Ga 0.08, Pb 0.92_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 63; `ORC-NFFTUHUJCK` |  |
| Phase transition | 633 K | 633 | Predel \[8\]; _alloy: Ga 0.97, Pb 0.03_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 50; `ORC-XJ3EXJGBQL` |  |
| Phase transition | 673 K | 673 | Predel \[8\]; _alloy: Ga 0.09, Pb 0.91_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 62; `ORC-MAFXAUAPHB` |  |
| Phase transition | 673 K | 673 | Predel \[8\]; _alloy: Ga 0.96, Pb 0.04_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 51; `ORC-ZN3PM4B64C` |  |
| Phase transition | 680 K | 680 | This work, series a; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 20; `ORC-RDEYWVB5NL` |  |
| Phase transition | 690 K | 690 | This work, series a; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 21; `ORC-NA6NSO2BFM` |  |
| Phase transition | 713 K | 713 | Predel \[8\]; _alloy: Ga 0.95, Pb 0.05_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 52; `ORC-S7YZRO4K4C` |  |
| Phase transition | 713 K | 713 | Predel \[8\]; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 61; `ORC-UPNAEUUQU3` |  |
| Phase transition | 715 K | 715 | This work, series a; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 4; `ORC-BLIJSSGPSH` |  |
| Phase transition | 720 K | 720 | This work, series a; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 5; `ORC-4WMODXVRCT` |  |
| Phase transition | 753 K | 753 | Predel \[8\]; _alloy: Ga 0.13, Pb 0.87_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 60; `ORC-32LR27RGCP` |  |
| Phase transition | 753 K | 753 | Predel \[8\]; _alloy: Ga 0.93, Pb 0.07_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 53; `ORC-6IGEDYMYD3` |  |
| Phase transition | 785 K | 785 | This work, series a; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 18; `ORC-KOUTE6K2CZ` |  |
| Phase transition | 793 K | 793 | Predel \[8\]; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 54; `ORC-F42HHLO5VO` |  |
| Phase transition | 793 K | 793 | Predel \[8\]; _alloy: Ga 0.17, Pb 0.83_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 59; `ORC-IDEHPD5XVJ` |  |
| Phase transition | 795 K | 795 | This work, series a; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 19; `ORC-FNCTUCBZF5` |  |
| Phase transition | 830 K | 830 | This work, series a; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 6; `ORC-GLK4RY35AC` |  |
| Phase transition | 833 K | 833 | Predel \[8\]; _alloy: Ga 0.86, Pb 0.14_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 55; `ORC-445OHACX26` |  |
| Phase transition | 833 K | 833 | Predel \[8\]; _alloy: Ga 0.26, Pb 0.74_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 58; `ORC-UV5BVBZYBT` |  |
| Phase transition | 835 K | 835 | This work, series a; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 7; `ORC-QPQS5ZYCVK` |  |
| Phase transition | 845 K | 845 | This work, series a; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 16; `ORC-G62VZWULCP` |  |
| Phase transition | 850 K | 850 | This work, series a; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 17; `ORC-QYRSK7AJ7P` |  |
| Phase transition | 855 K | 855 | This work, series a; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 8; `ORC-YJEPDSTACQ` |  |
| Phase transition | 860 K | 860 | This work, series a; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 9; `ORC-CGILC3YIRA` |  |
| Phase transition | 870 K | 870 | This work, series a; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 14; `ORC-3WO4IU3DBS` |  |
| Phase transition | 870 K | 870 | This work, series a; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 10; `ORC-7QEGWSDG6R` |  |
| Phase transition | 870 K | 870 | This work, series b; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 46; `ORC-5ITARI5FK4` |  |
| Phase transition | 871 K | 871 | This work, series b; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 47; `ORC-HCVU2OCFAC` |  |
| Phase transition | 872 K | 872 | This work, series b; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 44; `ORC-FA4C6AQPVN` |  |
| Phase transition | 873 K | 873 | Predel \[8\]; _alloy: Ga 0.41, Pb 0.59_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 57; `ORC-DZEIN7WT32` |  |
| Phase transition | 873 K | 873 | Predel \[8\]; _alloy: Ga 0.76, Pb 0.24_ | experimental | [2] Mathon 1996; _cites Predel 1959_ | Table 5, p. 7, row 56; `ORC-YRTBT7N62V` |  |
| Phase transition | 873 K | 873 | This work, series b; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 32; `ORC-G72JJEMPJP` |  |
| Phase transition | 873 K | 873 | This work, series b; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 45; `ORC-XRY5RGG5BL` |  |
| Phase transition | 874 K | 874 | This work, series b; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 33; `ORC-4I2IFTCPCS` |  |
| Phase transition | 874 K | 874 | This work, series b; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 34; `ORC-EFY54QONZN` |  |
| Phase transition | 874 K | 874 | This work, series b; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 42; `ORC-RPCPY7EJCA` |  |
| Phase transition | 875 K | 875 | This work, series a; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 15; `ORC-K4FAIKFDPA` |  |
| Phase transition | 875 K | 875 | This work, series a; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 12; `ORC-MQ2LPPLOUU` |  |
| Phase transition | 875 K | 875 | This work, series b; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 38; `ORC-HWZJXWG3WG` |  |
| Phase transition | 875 K | 875 | This work, series b; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 36; `ORC-NCNJNGOGLC` |  |
| Phase transition | 875 K | 875 | This work, series b; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 40; `ORC-TOZD3S5QNL` |  |
| Phase transition | 875 K | 875 | This work, series b; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 43; `ORC-TV7WYVW7KR` |  |
| Phase transition | 875 K | 875 | This work, series b; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 35; `ORC-VZZCM6EG45` |  |
| Phase transition | 876 K | 876 | This work, series b; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 41; `ORC-7HKMRELG2K` |  |
| Phase transition | 876 K | 876 | This work, series b; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 37; `ORC-M23VMDUR5L` |  |
| Phase transition | 876 K | 876 | This work, series b; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 39; `ORC-NDUJXGROJQ` |  |
| Phase transition | 879 K | 879 | This work, series a; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 11; `ORC-OP5OBMY2WY` |  |
| Phase transition | 880 K | 880 | This work, series a; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 5, p. 7, row 13; `ORC-WN6FJKU4VN` |  |

### Phase equilibrium (17)

Table: Phase equilibrium, Ga–Pb system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| Phase composition |  | 473.15 | L2 + (Pb); _(Pb): Ga 9.000e-4, Pb 0.9991_ | experimental | [1] Ansara 1991; _cites Greenwood 1959_ | Table 1, p. 1, row 9; `ORC-QSZ23YVMIS` |  |
| Phase composition |  | 523.15 | L2 + (Pb); _(Pb): Ga 0.0019, Pb 0.9981_ | experimental | [1] Ansara 1991; _cites Greenwood 1959_ | Table 1, p. 1, row 8; `ORC-STTK6ZJBT6` |  |
| Phase composition |  | 573.15 | L2 + (Pb); _(Pb): Ga 0.0042, Pb 0.9958_ | experimental | [1] Ansara 1991; _cites Greenwood 1959_ | Table 1, p. 1, row 7; `ORC-RJ5AIJM4YI` |  |
| Phase composition |  | 576.15 | L2 + (Pb); _(Pb): Ga 0.0045, Pb 0.9955_ | experimental | [1] Ansara 1991; _cites Greenwood 1959_ | Table 1, p. 1, row 6; `ORC-3TLPQHLLVN.dc38ea` |  |
| Phase composition |  | 586.15 | L2 + (Pb); _(Pb): Ga 0.0042, Pb 0.9958_ | experimental | [1] Ansara 1991; _cites Greenwood 1959_ | Table 1, p. 1, row 5; `ORC-ISSSLKIFPV` |  |
| Phase composition |  | 591.15 | L2 + (Pb); _L2: Ga 0.022, Pb 0.978_ | experimental | [1] Ansara 1991; _cites Puschin 1932_ [doi](https://doi.org/10.1002/zaac.19322090318) | Table 1, p. 1, row 3; `ORC-3VDYHR6F73` |  |
| Phase composition |  | 593.15 | L1 + L2; _L2: Ga 0.06, Pb 0.94; L1: Ga 0.98, Pb 0.02_ | experimental | [1] Ansara 1991; _cites ref. 59Pre_ | Table 1, p. 1, row 10; `ORC-EALCSVTPI2` |  |
| Phase composition |  | 594.15 | L2 + (Pb); _L2: Ga 0.08, Pb 0.92; (Pb): Ga 0.0023, Pb 0.9977_ | experimental | [1] Ansara 1991; _cites Puschin 1932_ [doi](https://doi.org/10.1002/zaac.19322090318) | Table 1, p. 1, row 2; `ORC-4TM3S7B44E` |  |
| Phase composition |  | 597.15 | L2 + (Pb); _L2: Ga 0.01, Pb 0.99_ | experimental | [1] Ansara 1991; _cites Greenwood 1959_ | Table 1, p. 1, row 4; `ORC-22DNNBR36G` |  |
| Phase composition |  | 597.65 | L2 + (Pb); _L2: Ga 0.03, Pb 0.97_ | experimental | [1] Ansara 1991; _cites Puschin 1932_ [doi](https://doi.org/10.1002/zaac.19322090318) | Table 1, p. 1, row 1; `ORC-2VZ5PSU7YW` |  |
| Phase composition |  | 633.15 | L1 + L2; _L2: Ga 0.08, Pb 0.92; L1: Ga 0.97, Pb 0.03_ | experimental | [1] Ansara 1991; _cites ref. 59Pre_ | Table 1, p. 1, row 11; `ORC-XIIIT5BVUR` |  |
| Phase composition |  | 673.15 | L1 + L2; _L2: Ga 0.09, Pb 0.91; L1: Ga 0.96, Pb 0.04_ | experimental | [1] Ansara 1991; _cites ref. 59Pre_ | Table 1, p. 1, row 12; `ORC-X625SCKLNL` |  |
| Phase composition |  | 713.15 | L1 + L2; _L2: Ga 0.1, Pb 0.9; L1: Ga 0.95, Pb 0.05_ | experimental | [1] Ansara 1991; _cites ref. 59Pre_ | Table 1, p. 1, row 13; `ORC-EB4CSWCHYP` |  |
| Phase composition |  | 753.15 | L1 + L2; _L2: Ga 0.13, Pb 0.87; L1: Ga 0.93, Pb 0.07_ | experimental | [1] Ansara 1991; _cites ref. 59Pre_ | Table 1, p. 1, row 14; `ORC-Q25NIJHAHX` |  |
| Phase composition |  | 793.15 | L1 + L2; _L2: Ga 0.17, Pb 0.83; L1: Ga 0.9, Pb 0.1_ | experimental | [1] Ansara 1991; _cites ref. 59Pre_ | Table 1, p. 1, row 15; `ORC-IETICRZG7J` |  |
| Phase composition |  | 833.15 | L1 + L2; _L2: Ga 0.26, Pb 0.74; L1: Ga 0.86, Pb 0.14_ | experimental | [1] Ansara 1991; _cites ref. 59Pre_ | Table 1, p. 1, row 16; `ORC-EDEORP57XL` |  |
| Phase composition |  | 873.15 | L1 + L2; _L2: Ga 0.41, Pb 0.59; L1: Ga 0.76, Pb 0.24_ | experimental | [1] Ansara 1991; _cites ref. 59Pre_ | Table 1, p. 1, row 17; `ORC-65XG6KIT77` |  |

### Mixing / partial (24)

Table: Mixing / partial, Ga–Pb system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| Enthalpy of mixing; _printed: Δmix H_m°_ | 2.27 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.21, Pb 0.79_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 23; `ORC-2E537HFMVF.27b049` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3.065 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.62, Pb 0.38_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 14; `ORC-2PTKDQW7QR.9a9ef3` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 2.75 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.35, Pb 0.65_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 20; `ORC-3JYXZEAZAR.a3c662` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3.2 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 16; `ORC-6XPBQR6WVN.93b402` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3.31 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.49, Pb 0.51_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 17; `ORC-AOAYBHI4GM.b1b2d8` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.71, Pb 0.29_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 13; `ORC-B36R3S265B.02a343` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 1.595 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.91, Pb 0.09_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 10; `ORC-CZDOO5ROV5.f2ed0b` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 2.185 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.85, Pb 0.15_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 12; `ORC-FAPV2E3LF6.09645f` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 1.695 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.89, Pb 0.11_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 11; `ORC-LP7UYVV7IO.c2b52d` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3.09 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 18; `ORC-NGI6UBRB2T.854a25` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3.245 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 15; `ORC-T4NFBK7TDT.0bf5e9` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 1.41 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.93, Pb 0.07_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 9; `ORC-UOG36DLI6D.3c1baf` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3.01 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.38, Pb 0.62_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 19; `ORC-UT564H5ZV2.d3fdb2` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 2.705 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.29, Pb 0.71_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 21; `ORC-WKQDYTWH2N.cac41f` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 2.59 kJ/mol (basis unstated) | 892 | liquid; _alloy: Ga 0.24, Pb 0.76_ | experimental | [2] Mathon 1996; _cites Miane 1992_ | Table 2, p. 3, row 22; `ORC-X6SZFDTKOV.0c7a0f` |  |
| Enthalpy of mixing; _printed: AmixH °_ | 3.85 kJ/mol (basis unstated) | 923 |  | experimental | [2] Mathon 1996; _cites Predel 1971_ [doi](https://doi.org/10.1016/0022-5088%2871%2990093-2) | p. 3; `ORC-JXZYZ7XT2P` | “Prede~ and Stein \[13\], by calorimetry at 923 K, have determined the integral molar enthalpy of mixing: the extremum of the AmixH ° =f(Xpb) curve is located at 3850 J mol-1 and Xeb = 0.52 (Table 2).” |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3.72794 kJ/mol (basis unstated) | 923 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996; _cites Predel 1971_ [doi](https://doi.org/10.1016/0022-5088%2871%2990093-2) | Table 2, p. 3, row 4; `ORC-4NTABAP7UK.a8bfd7` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3.0083 kJ/mol (basis unstated) | 923 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996; _cites Predel 1971_ [doi](https://doi.org/10.1016/0022-5088%2871%2990093-2) | Table 2, p. 3, row 8; `ORC-F3LQJJXLOO.6063de` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 2.71123 kJ/mol (basis unstated) | 923 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996; _cites Predel 1971_ [doi](https://doi.org/10.1016/0022-5088%2871%2990093-2) | Table 2, p. 3, row 2; `ORC-GYC2ORGW3N.85a586` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3.29699 kJ/mol (basis unstated) | 923 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996; _cites Predel 1971_ [doi](https://doi.org/10.1016/0022-5088%2871%2990093-2) | Table 2, p. 3, row 3; `ORC-OPCXQPPIPO.56c5ed` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 1.62758 kJ/mol (basis unstated) | 923 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996; _cites Predel 1971_ [doi](https://doi.org/10.1016/0022-5088%2871%2990093-2) | Table 2, p. 3, row 1; `ORC-QWWWNWEUXZ.7e2bac` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3.77815 kJ/mol (basis unstated) | 923 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996; _cites Predel 1971_ [doi](https://doi.org/10.1016/0022-5088%2871%2990093-2) | Table 2, p. 3, row 6; `ORC-UIFEIFYW4B.8bc264` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3.51874 kJ/mol (basis unstated) | 923 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996; _cites Predel 1971_ [doi](https://doi.org/10.1016/0022-5088%2871%2990093-2) | Table 2, p. 3, row 7; `ORC-ULK7AZ46Z5.2b565b` |  |
| Enthalpy of mixing; _printed: Δmix H_m°_ | 3.85346 kJ/mol (basis unstated) | 923 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996; _cites Predel 1971_ [doi](https://doi.org/10.1016/0022-5088%2871%2990093-2) | Table 2, p. 3, row 5; `ORC-W7XHKZGMOU.99dc5e` |  |

### Heat capacity / entropy / enthalpy (717)

Table: Heat capacity / entropy / enthalpy, Ga–Pb system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| Heat capacity; _printed: Cp (exp)_ | 29.51 J/mol (basis unstated)/K | 600 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 4; `ORC-2FUEBQYXEK.cd3797` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.89 J/mol (basis unstated)/K | 600 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 6; `ORC-2UDWALQ7UU.b9f709` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.8 J/mol (basis unstated)/K | 600 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 5; `ORC-AAIOSWSAEP.475b62` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.09 J/mol (basis unstated)/K | 600 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 2; `ORC-JQE6ZEMYML.d0bdec` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.11 J/mol (basis unstated)/K | 600 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 3; `ORC-LYOXNBZPQA.f79402` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.39 J/mol (basis unstated)/K | 600 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 7; `ORC-M2BOG5LIGH.e4caea` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.83 J/mol (basis unstated)/K | 600 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 8; `ORC-OJXYVY3B3M.88ec58` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.41 J/mol (basis unstated)/K | 600 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 9; `ORC-YFTRSJ5ZF3.54b734` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.24 J/mol (basis unstated)/K | 600 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 1; `ORC-ZXSS74KIGS.cde5c3` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.23 J/mol (basis unstated)/K | 605 | L1 + L2; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 11; `ORC-BR4GM6PHH2.5856c1` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.34 J/mol (basis unstated)/K | 605 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 12; `ORC-2UUUEFPRIR.df48a5` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.83 J/mol (basis unstated)/K | 605 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 15; `ORC-5QBRD65DBB.512541` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.71 J/mol (basis unstated)/K | 605 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 17; `ORC-64HZFAQBX4.898117` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.49 J/mol (basis unstated)/K | 605 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 10; `ORC-CGJNC4GSFV.d41754` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.63 J/mol (basis unstated)/K | 605 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 13; `ORC-IBTGWAH2FL.ba60c2` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.53 J/mol (basis unstated)/K | 605 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 16; `ORC-QCUCYFJYTE.a1745d` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.27 J/mol (basis unstated)/K | 605 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 18; `ORC-T4DJQUMBNW.ab376a` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.87 J/mol (basis unstated)/K | 605 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 14; `ORC-XVJWMRQH4Y.73c521` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.69 J/mol (basis unstated)/K | 610 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 27; `ORC-5LQTJMUAGB.0ca29e` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.89 J/mol (basis unstated)/K | 610 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 26; `ORC-CPOJON4BM5.1b2ad8` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.33 J/mol (basis unstated)/K | 610 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 19; `ORC-EOTXZYOSTO.968442` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.08 J/mol (basis unstated)/K | 610 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 23; `ORC-LDCMJEMBAM.6c905e` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.47 J/mol (basis unstated)/K | 610 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 25; `ORC-RC6IUDKXFR.2f936f` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.13 J/mol (basis unstated)/K | 610 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 20; `ORC-SHCEQK5RVH.6a3412` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.77 J/mol (basis unstated)/K | 610 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 22; `ORC-ZJJZ5W42UD.801006` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.34 J/mol (basis unstated)/K | 610 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 21; `ORC-ZM3FLKA5V4.e014f7` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.11 J/mol (basis unstated)/K | 610 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 24; `ORC-ZUVZLMFO4M.c6a4e4` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.93 J/mol (basis unstated)/K | 615 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 33; `ORC-3BSYMIH5IF.dbaaf5` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.97 J/mol (basis unstated)/K | 615 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 32; `ORC-5JARFIVUDK.944295` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.03 J/mol (basis unstated)/K | 615 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 35; `ORC-76ZRKZVFZN.164ac9` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.43 J/mol (basis unstated)/K | 615 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 30; `ORC-AG3D4MUSMX.16aa6e` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.69 J/mol (basis unstated)/K | 615 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 34; `ORC-LMKCZLP4V3.1abd00` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.37 J/mol (basis unstated)/K | 615 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 29; `ORC-XAFXWIT4AO.92ce1a` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.57 J/mol (basis unstated)/K | 615 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 28; `ORC-YLDRTRHGRO.8eb9fc` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.54 J/mol (basis unstated)/K | 615 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 31; `ORC-ZERUSPDBTR.1249b5` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.75 J/mol (basis unstated)/K | 615 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 36; `ORC-ZRKG5Y4JYY.d8fb84` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.11 J/mol (basis unstated)/K | 620 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 44; `ORC-2BGCLGS7UZ.3d0b15` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.19 J/mol (basis unstated)/K | 620 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 38; `ORC-A2CCCJZ2ER.726642` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.97 J/mol (basis unstated)/K | 620 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 41; `ORC-BM2SFBSCFR.42c920` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.25 J/mol (basis unstated)/K | 620 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 39; `ORC-BSFFBS2G62.f38115` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.91 J/mol (basis unstated)/K | 620 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 45; `ORC-NPZX5REXE3.0c6280` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.93 J/mol (basis unstated)/K | 620 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 40; `ORC-P5THSFDN7U.0a722a` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.61 J/mol (basis unstated)/K | 620 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 37; `ORC-QD6ANQIZGT.190cbb` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.77 J/mol (basis unstated)/K | 620 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 43; `ORC-RR6QW7KKH7.680908` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.85 J/mol (basis unstated)/K | 620 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 42; `ORC-SD5HVAYZPV.900c61` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.69 J/mol (basis unstated)/K | 625 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 46; `ORC-2LGBBPLVO4.e06fcf` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.73 J/mol (basis unstated)/K | 625 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 52; `ORC-F6CZ2M3MP5.a4c0ce` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.37 J/mol (basis unstated)/K | 625 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 47; `ORC-GXZLMI4UKK.4724a8` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.79 J/mol (basis unstated)/K | 625 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 54; `ORC-HA4C254CG5.3dfea2` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.71 J/mol (basis unstated)/K | 625 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 49; `ORC-LZIBJQ2YOY.d810cb` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.07 J/mol (basis unstated)/K | 625 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 51; `ORC-NRSHJWVWLW.869859` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.21 J/mol (basis unstated)/K | 625 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 48; `ORC-PAKPNUPQGZ.1e2f8f` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.04 J/mol (basis unstated)/K | 625 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 50; `ORC-VVPJHFSSUZ.6b5e20` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.92 J/mol (basis unstated)/K | 625 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 53; `ORC-ZQU3UWJGPR.f93cfc` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.43 J/mol (basis unstated)/K | 630 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 56; `ORC-457LVW2UBJ.8e5888` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.91 J/mol (basis unstated)/K | 630 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 59; `ORC-FTW3HXBCIM.740e14` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.71 J/mol (basis unstated)/K | 630 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 58; `ORC-GH5TU7MQPN.1f9ab8` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.21 J/mol (basis unstated)/K | 630 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 62; `ORC-H3LLVBVYAN.0d03d1` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.25 J/mol (basis unstated)/K | 630 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 57; `ORC-JZGJC3HVYQ.b7069d` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.13 J/mol (basis unstated)/K | 630 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 60; `ORC-PKDL7V7O57.6bb5ae` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.85 J/mol (basis unstated)/K | 630 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 63; `ORC-Q75VRGS7U5.20c08a` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.73 J/mol (basis unstated)/K | 630 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 61; `ORC-RRCFGUZH5Z.d0d2e5` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.44 J/mol (basis unstated)/K | 630 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 55; `ORC-RWI4WG546W.f4382c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.91 J/mol (basis unstated)/K | 635 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 69; `ORC-3BTL2HUIKE.e51c82` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.51 J/mol (basis unstated)/K | 635 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 66; `ORC-5JXNRVRGVB.5110ff` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.01 J/mol (basis unstated)/K | 635 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 67; `ORC-C3YFFH2W6F.813810` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.17 J/mol (basis unstated)/K | 635 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 72; `ORC-E5JWZASRYV.27715b` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.11 J/mol (basis unstated)/K | 635 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 68; `ORC-GL6LFQIJVU.c9d086` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.24 J/mol (basis unstated)/K | 635 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 71; `ORC-PKVKL44LPP.3bbba9` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.49 J/mol (basis unstated)/K | 635 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 64; `ORC-RKAG7AIIX7.d44fb3` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.24 J/mol (basis unstated)/K | 635 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 65; `ORC-VO2FTD75UO.014ad8` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.87 J/mol (basis unstated)/K | 635 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 70; `ORC-ZLAUYPLPWY.35a107` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.87 J/mol (basis unstated)/K | 640 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 78; `ORC-22R7USGF4U.96a75e` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.79 J/mol (basis unstated)/K | 640 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 73; `ORC-2F32T3LN5V.029df6` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.19 J/mol (basis unstated)/K | 640 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 74; `ORC-5RW4N4EDA5.a21c7b` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.13 J/mol (basis unstated)/K | 640 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 80; `ORC-6G3BVPE6UF.272fd3` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.63 J/mol (basis unstated)/K | 640 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 79; `ORC-6RC5VKKGVI.c52d1a` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.97 J/mol (basis unstated)/K | 640 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 76; `ORC-DLCYTBXFKE.2561be` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.15 J/mol (basis unstated)/K | 640 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 77; `ORC-G4KV4NOS3U.57d3ce` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.29 J/mol (basis unstated)/K | 640 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 75; `ORC-ONL6VZYMFI.5f560a` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.45 J/mol (basis unstated)/K | 640 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 81; `ORC-XRNFNSYABM.0710cd` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.43 J/mol (basis unstated)/K | 645 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 83; `ORC-2SYF5YCLGI.a796d4` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.55 J/mol (basis unstated)/K | 645 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 84; `ORC-FEVNDDP5UI.9ac66f` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.01 J/mol (basis unstated)/K | 645 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 87; `ORC-HH62ZULV44.ef9168` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.41 J/mol (basis unstated)/K | 645 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 89; `ORC-HKLGWHZEUL.755508` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.05 J/mol (basis unstated)/K | 645 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 85; `ORC-K465CCQW5K.241f50` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.71 J/mol (basis unstated)/K | 645 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 88; `ORC-MEEH2UZ4IM.a6f409` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.37 J/mol (basis unstated)/K | 645 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 90; `ORC-QAX2RPPEVO.93b63d` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.81 J/mol (basis unstated)/K | 645 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 82; `ORC-SIVZZBV64F.44c84a` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.01 J/mol (basis unstated)/K | 645 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 86; `ORC-ZMN4UARBYS.e3bea7` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.51 J/mol (basis unstated)/K | 650 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 93; `ORC-6DP7SDR37S.435d1c` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.63 J/mol (basis unstated)/K | 650 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 91; `ORC-B4B7ZEBPUK.e7b18c` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.63 J/mol (basis unstated)/K | 650 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 97; `ORC-BC2HSMC2HQ.212d19` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.51 J/mol (basis unstated)/K | 650 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 92; `ORC-HPXEYOR6MD.e46599` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.19 J/mol (basis unstated)/K | 650 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 95; `ORC-IN26HHSPHG.5d82df` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.73 J/mol (basis unstated)/K | 650 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 99; `ORC-MAVUFXM3SV.64d6da` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.93 J/mol (basis unstated)/K | 650 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 96; `ORC-NGLOGFFOZY.a25c74` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.45 J/mol (basis unstated)/K | 650 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 98; `ORC-OE7UTZ5POE.49b51a` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.83 J/mol (basis unstated)/K | 650 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 94; `ORC-XXG6FVGPWS.53ca5e` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.43 J/mol (basis unstated)/K | 655 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 102; `ORC-FLD4FQOJXR.f990cb` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.73 J/mol (basis unstated)/K | 655 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 106; `ORC-GWSBNMUGB7.0615cb` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.19 J/mol (basis unstated)/K | 655 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 105; `ORC-H6ODSEGF7C.7e34ea` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.25 J/mol (basis unstated)/K | 655 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 104; `ORC-HQCVVWKDHJ.9ddb49` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.69 J/mol (basis unstated)/K | 655 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 108; `ORC-IFRCWHG6SM.27202f` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.31 J/mol (basis unstated)/K | 655 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 107; `ORC-NFEDNTAQ7Q.aba15d` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.97 J/mol (basis unstated)/K | 655 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 100; `ORC-S4X2PY4XXU.bb696e` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.37 J/mol (basis unstated)/K | 655 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 101; `ORC-TPXGO4OJA7.dda964` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.79 J/mol (basis unstated)/K | 655 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 103; `ORC-ZMUKWCUQ3X.b580bf` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.89 J/mol (basis unstated)/K | 660 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 114; `ORC-2RA4SKODAT.a48fb7` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.29 J/mol (basis unstated)/K | 660 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 116; `ORC-3G357TU4OU.6e0719` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.09 J/mol (basis unstated)/K | 660 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 112; `ORC-4W7IJXFXXN.f18b6d` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.34 J/mol (basis unstated)/K | 660 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 111; `ORC-CXV6D4NPBN.0af88a` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.29 J/mol (basis unstated)/K | 660 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 110; `ORC-EJVTUDZP7H.51c84b` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.71 J/mol (basis unstated)/K | 660 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 117; `ORC-OKB7Z7Q7KH.958cae` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.01 J/mol (basis unstated)/K | 660 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 109; `ORC-SHXFSOE3RI.1b39bb` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.11 J/mol (basis unstated)/K | 660 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 113; `ORC-SYPOU3GQAU.e0faa6` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.95 J/mol (basis unstated)/K | 660 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 115; `ORC-VV5A2G6XBR.1db6c1` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.53 J/mol (basis unstated)/K | 665 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 120; `ORC-AP2MR7NDV4.b241d1` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.91 J/mol (basis unstated)/K | 665 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 124; `ORC-FCRI76FBZW.af6ffa` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.01 J/mol (basis unstated)/K | 665 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 122; `ORC-FTCZ25RG2A.51d68b` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.57 J/mol (basis unstated)/K | 665 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 125; `ORC-M4BDKMFDMF.88a48a` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.51 J/mol (basis unstated)/K | 665 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 119; `ORC-MOZTRRNI6O.8fcda5` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.07 J/mol (basis unstated)/K | 665 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 118; `ORC-RARCNONKYA.bd6db8` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.21 J/mol (basis unstated)/K | 665 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 123; `ORC-SR3XFSMYDX.8b2dcb` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.71 J/mol (basis unstated)/K | 665 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 121; `ORC-UTS7OTGGLT.c9de34` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.65 J/mol (basis unstated)/K | 665 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 126; `ORC-WZK536FZP6.50c375` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.61 J/mol (basis unstated)/K | 670 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 134; `ORC-2IGW7UT5VN.664b51` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.71 J/mol (basis unstated)/K | 670 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 129; `ORC-5HVXK7P4RU.34b8bf` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.57 J/mol (basis unstated)/K | 670 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 128; `ORC-6XFUBH2O2W.9d1800` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.19 J/mol (basis unstated)/K | 670 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 131; `ORC-EW5R67Y5GO.b93dea` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.77 J/mol (basis unstated)/K | 670 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 130; `ORC-I7GAGFOGQT.c9421a` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.73 J/mol (basis unstated)/K | 670 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 133; `ORC-ORFLUMNZ3B.a266c4` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.91 J/mol (basis unstated)/K | 670 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 132; `ORC-TOONYFX6UM.b6a3a3` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.37 J/mol (basis unstated)/K | 670 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 135; `ORC-XVC6RBPIJD.d56e28` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.19 J/mol (basis unstated)/K | 670 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 127; `ORC-ZFPQJBMYFY.42704b` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.81 J/mol (basis unstated)/K | 675 | L1 + L2; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 142; `ORC-INPJXUWX3U.fae339` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.79 J/mol (basis unstated)/K | 675 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 143; `ORC-2ZDDITDTDY.ae893b` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.05 J/mol (basis unstated)/K | 675 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 139; `ORC-5FO6JRSRYU.862b94` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.31 J/mol (basis unstated)/K | 675 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 140; `ORC-C73RBPOR4I.39054a` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.97 J/mol (basis unstated)/K | 675 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 136; `ORC-FVPOJK5GHD.ffc709` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.49 J/mol (basis unstated)/K | 675 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 137; `ORC-T4DGTTA3CW.e0cee5` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.43 J/mol (basis unstated)/K | 675 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 138; `ORC-TSMKVLLAKW.da255b` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.87 J/mol (basis unstated)/K | 675 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 141; `ORC-V335SVMCGC.5ecd12` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.01 J/mol (basis unstated)/K | 675 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 144; `ORC-XHBMOA5EN3.a809a2` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.11 J/mol (basis unstated)/K | 680 | L1 + L2; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 148; `ORC-ZPQM5C5LBJ.c75cc6` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.07 J/mol (basis unstated)/K | 680 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 150; `ORC-DKKC5X6XHE.7029b2` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.81 J/mol (basis unstated)/K | 680 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 153; `ORC-GE3PZN2HSM.bbed83` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.13 J/mol (basis unstated)/K | 680 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 145; `ORC-JPVCVLCVH6.01c328` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.01 J/mol (basis unstated)/K | 680 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 149; `ORC-OFDZAWJJHN.a7e0f9` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.87 J/mol (basis unstated)/K | 680 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 151; `ORC-PB2MWO63HD.fc1fb2` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.63 J/mol (basis unstated)/K | 680 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 146; `ORC-S5KAOVHPFE.f56cac` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.67 J/mol (basis unstated)/K | 680 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 152; `ORC-V27QNCQOHB.cac1a9` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.77 J/mol (basis unstated)/K | 680 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 147; `ORC-VKTTMXCHDW.8e1795` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.23 J/mol (basis unstated)/K | 685 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 162; `ORC-3A3U4GNMGG.4d041c` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.99 J/mol (basis unstated)/K | 685 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 160; `ORC-67L7L2OEIU.049419` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.71 J/mol (basis unstated)/K | 685 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 155; `ORC-6DVGXCLLAE.9fbef8` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.24 J/mol (basis unstated)/K | 685 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 158; `ORC-AGPARXBXCP.808773` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.29 J/mol (basis unstated)/K | 685 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 154; `ORC-F7VG5FSICN.21b5c8` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.13 J/mol (basis unstated)/K | 685 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 159; `ORC-JFIRRAAY4Z.476281` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.11 J/mol (basis unstated)/K | 685 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 157; `ORC-TXDJUDYXHC.a642aa` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.67 J/mol (basis unstated)/K | 685 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 161; `ORC-V73BK3F3LF.e22253` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.81 J/mol (basis unstated)/K | 685 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 156; `ORC-WPD6ABJYQ3.9609b2` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.27 J/mol (basis unstated)/K | 690 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 171; `ORC-3DVLI232P3.59d0bc` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.51 J/mol (basis unstated)/K | 690 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 164; `ORC-ITY6PMU2WV.896858` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.91 J/mol (basis unstated)/K | 690 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 170; `ORC-KDFCZ6ORIX.eb5e9f` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.53 J/mol (basis unstated)/K | 690 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 165; `ORC-MRGA6EHNPZ.ebc82a` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.37 J/mol (basis unstated)/K | 690 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 163; `ORC-R3CPPDK4KK.a0ad4f` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.89 J/mol (basis unstated)/K | 690 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 166; `ORC-SERBEV2PWC.a066d2` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.77 J/mol (basis unstated)/K | 690 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 169; `ORC-STMSQCIJM3.ba84c9` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.43 J/mol (basis unstated)/K | 690 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 167; `ORC-W6EY7QKQLK.95034e` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.97 J/mol (basis unstated)/K | 690 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 168; `ORC-WQKB6EVV27.6bff12` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.95 J/mol (basis unstated)/K | 695 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 179; `ORC-B7ZD2N55HL.bc4078` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.24 J/mol (basis unstated)/K | 695 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 176; `ORC-DGZDHISFOZ.5bf988` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.47 J/mol (basis unstated)/K | 695 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 173; `ORC-OZKFUGYWSY.810a2c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.93 J/mol (basis unstated)/K | 695 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 177; `ORC-P46ZZYXUIX.7a4231` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.81 J/mol (basis unstated)/K | 695 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 174; `ORC-SWUQGXHKWR.55f64c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.15 J/mol (basis unstated)/K | 695 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 175; `ORC-VRRS6PGPWV.71378b` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.83 J/mol (basis unstated)/K | 695 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 178; `ORC-VUAN6DMFLX.a63a02` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.07 J/mol (basis unstated)/K | 695 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 180; `ORC-WQ3G5MQDAW.1d3141` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.13 J/mol (basis unstated)/K | 695 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 172; `ORC-ZGMOTWYZ6Z.573da3` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.47 J/mol (basis unstated)/K | 700 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 182; `ORC-573DWZZMBY.884f2c` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.37 J/mol (basis unstated)/K | 700 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 181; `ORC-GG6LGTCWHP.6e7128` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.83 J/mol (basis unstated)/K | 700 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 187; `ORC-JDB7MQZBSC.207bbf` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.31 J/mol (basis unstated)/K | 700 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 185; `ORC-LHPZO6OUZ4.c1618c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.15 J/mol (basis unstated)/K | 700 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 189; `ORC-QDZ6CBUNKM.76ecb9` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.93 J/mol (basis unstated)/K | 700 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 184; `ORC-TMGHRXEF7T.3b14ae` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.73 J/mol (basis unstated)/K | 700 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 188; `ORC-URLOWXMRNU.92f4e8` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.59 J/mol (basis unstated)/K | 700 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 183; `ORC-UU6ZH5IYGM.11939d` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.15 J/mol (basis unstated)/K | 700 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 186; `ORC-YAZFRUNDVU.7cbe86` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.01 J/mol (basis unstated)/K | 705 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 196; `ORC-4LZVKMLBTO.5c4615` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.81 J/mol (basis unstated)/K | 705 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 192; `ORC-7G5URUCMZE.2b34d0` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.19 J/mol (basis unstated)/K | 705 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 190; `ORC-AIIFM2NP2A.c3b0d9` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.59 J/mol (basis unstated)/K | 705 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 191; `ORC-OIJ6ZOKTZH.840dc2` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.37 J/mol (basis unstated)/K | 705 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 194; `ORC-ROWYZ6UCYJ.2d11ad` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.81 J/mol (basis unstated)/K | 705 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 193; `ORC-RUZNFZSFWN.6dcb35` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.21 J/mol (basis unstated)/K | 705 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 198; `ORC-SMX5XC22TF.cc8921` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.29 J/mol (basis unstated)/K | 705 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 195; `ORC-TSGWTBQBSN.2fb5e2` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.97 J/mol (basis unstated)/K | 705 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 197; `ORC-UPKWQNNM7E.eb8903` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.81 J/mol (basis unstated)/K | 710 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 199; `ORC-26KJ3E54OT.e7a317` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.11 J/mol (basis unstated)/K | 710 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 204; `ORC-2EOPLKTG6C.582da6` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.71 J/mol (basis unstated)/K | 710 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 200; `ORC-3AI3XIN3OB.89d0fd` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.23 J/mol (basis unstated)/K | 710 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 205; `ORC-EME36IPYO6.6fa82e` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.87 J/mol (basis unstated)/K | 710 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 202; `ORC-GLT7KQTDBP.f983cb` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.69 J/mol (basis unstated)/K | 710 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 201; `ORC-I64BSLIZMW.e91d9a` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.19 J/mol (basis unstated)/K | 710 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 203; `ORC-SZW7FNCGNP.a449e2` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.11 J/mol (basis unstated)/K | 710 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 206; `ORC-TPBYXVX2Z6.05e7a3` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.17 J/mol (basis unstated)/K | 710 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 207; `ORC-WIUFC7M6KZ.4b4f5d` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.21 J/mol (basis unstated)/K | 715 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 216; `ORC-3NM5ENDX4K.bd9e83` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.85 J/mol (basis unstated)/K | 715 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 210; `ORC-4K57VVQPJU.010ccc` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.03 J/mol (basis unstated)/K | 715 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 211; `ORC-7R2B2HFWS3.a9c0af` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.17 J/mol (basis unstated)/K | 715 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 213; `ORC-ARKUS4TCGA.40fa7d` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.07 J/mol (basis unstated)/K | 715 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 208; `ORC-DD62EBQDX3.ee1a89` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.07 J/mol (basis unstated)/K | 715 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 214; `ORC-ILT7DY4NQ4.f6b1a5` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.93 J/mol (basis unstated)/K | 715 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 215; `ORC-J23O2B7KQK.8af2f5` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.83 J/mol (basis unstated)/K | 715 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 209; `ORC-N7F2Q7GU2G.c67de2` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.24 J/mol (basis unstated)/K | 715 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 212; `ORC-NEFQTQFDQF.08b064` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.79 J/mol (basis unstated)/K | 720 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 220; `ORC-4WELTQLLGC.c669a8` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.11 J/mol (basis unstated)/K | 720 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 225; `ORC-5ZFW2GPHNS.f7883d` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.61 J/mol (basis unstated)/K | 720 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 218; `ORC-CWUHO6UZZM.c14278` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.21 J/mol (basis unstated)/K | 720 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 223; `ORC-JSZ6SF2VT3.2e41a4` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.19 J/mol (basis unstated)/K | 720 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 221; `ORC-LF4QRYSSOR.493600` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.51 J/mol (basis unstated)/K | 720 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 217; `ORC-VQDLCPACDZ.5049ae` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.61 J/mol (basis unstated)/K | 720 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 219; `ORC-XCXFA4HFFN.d6bfd0` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.41 J/mol (basis unstated)/K | 720 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 222; `ORC-YW5DRKFEAA.5b712f` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.21 J/mol (basis unstated)/K | 720 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 224; `ORC-YY2CG6V437.4411a5` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.33 J/mol (basis unstated)/K | 725 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 232; `ORC-2PTN427ME6.e22b07` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.09 J/mol (basis unstated)/K | 725 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 229; `ORC-CEAD4P4TGI.7bd1dc` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.17 J/mol (basis unstated)/K | 725 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 233; `ORC-CQOLOTHHLX.f6e5ff` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.41 J/mol (basis unstated)/K | 725 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 230; `ORC-DW7PE5XMVD.0acfe4` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.19 J/mol (basis unstated)/K | 725 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 231; `ORC-FBPCAIQNNR.c8853b` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.87 J/mol (basis unstated)/K | 725 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 227; `ORC-HV4SWDRNHI.16e7d1` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.65 J/mol (basis unstated)/K | 725 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 228; `ORC-PLGVCIO5AK.c0c54f` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.17 J/mol (basis unstated)/K | 725 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 234; `ORC-U7EU4WTUMJ.bd1926` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.57 J/mol (basis unstated)/K | 725 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 226; `ORC-UMNAO6K4XP.86e0fd` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.43 J/mol (basis unstated)/K | 730 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 242; `ORC-5VZQ32UZP3.bfb983` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.47 J/mol (basis unstated)/K | 730 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 239; `ORC-AKRF77KJRC.8903bd` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.03 J/mol (basis unstated)/K | 730 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 241; `ORC-B6LIIFEFQY.8c5dd8` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.11 J/mol (basis unstated)/K | 730 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 240; `ORC-CSSEJ4TQQE.d0c6b9` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.15 J/mol (basis unstated)/K | 730 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 243; `ORC-DWWMX3WBDI.fe0a81` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.37 J/mol (basis unstated)/K | 730 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 235; `ORC-EK5EQNL7DP.c2bb9f` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.87 J/mol (basis unstated)/K | 730 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 237; `ORC-HL7MILRP5D.631178` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.05 J/mol (basis unstated)/K | 730 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 238; `ORC-PZAYJ2VZK2.158216` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.71 J/mol (basis unstated)/K | 730 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 236; `ORC-XGAK3M4NZW.60fb0c` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.07 J/mol (basis unstated)/K | 735 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 250; `ORC-4PHM4FLTKW.56dcd3` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.31 J/mol (basis unstated)/K | 735 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 248; `ORC-54N3KSNAZ2.60853e` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.29 J/mol (basis unstated)/K | 735 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 249; `ORC-6BHTOHHXSJ.091691` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.03 J/mol (basis unstated)/K | 735 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 246; `ORC-DETWOVBLJG.a6dbf2` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.31 J/mol (basis unstated)/K | 735 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 244; `ORC-FTW25R4RZV.718c2b` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.81 J/mol (basis unstated)/K | 735 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 247; `ORC-IDMNXYNBZG.2641cf` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.24 J/mol (basis unstated)/K | 735 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 251; `ORC-RORNAKV3X7.478099` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.77 J/mol (basis unstated)/K | 735 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 245; `ORC-U5GC3SGQ73.24e2bc` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.11 J/mol (basis unstated)/K | 735 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 252; `ORC-US4EPG7HRM.97879d` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.17 J/mol (basis unstated)/K | 740 | L1 + L2; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 258; `ORC-CL7J4QU3DC.708501` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.27 J/mol (basis unstated)/K | 740 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 253; `ORC-2AXHGMMYVC.a01d24` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.31 J/mol (basis unstated)/K | 740 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 260; `ORC-4RF4K7TIDW.2a6539` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.45 J/mol (basis unstated)/K | 740 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 257; `ORC-D5PC5T67BS.df2222` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.17 J/mol (basis unstated)/K | 740 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 256; `ORC-EWKIJGWHHV.fc3dde` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.29 J/mol (basis unstated)/K | 740 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 259; `ORC-FO7ADTQF33.5a6942` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.83 J/mol (basis unstated)/K | 740 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 255; `ORC-OGILEOYA5N.e11811` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.71 J/mol (basis unstated)/K | 740 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 254; `ORC-RXVRBM72NH.5562fa` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.09 J/mol (basis unstated)/K | 740 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 261; `ORC-YSGUNSJQTN.ee2682` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.13 J/mol (basis unstated)/K | 745 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 270; `ORC-5AWXGIGSLR.d0b99f` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.97 J/mol (basis unstated)/K | 745 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 264; `ORC-7PZ7P7CNUG.9044b0` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.49 J/mol (basis unstated)/K | 745 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 269; `ORC-B7WNOS7IXB.934c14` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.39 J/mol (basis unstated)/K | 745 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 262; `ORC-BPMQZHSI56.fcd419` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.41 J/mol (basis unstated)/K | 745 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 267; `ORC-CGNAO4BBUM.56b3dc` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.59 J/mol (basis unstated)/K | 745 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 266; `ORC-ETIQWAHOSO.61d8f5` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.17 J/mol (basis unstated)/K | 745 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 268; `ORC-PJE3O4OIEP.bc5ccb` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.97 J/mol (basis unstated)/K | 745 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 263; `ORC-TKZ36PAV2S.2cf975` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.07 J/mol (basis unstated)/K | 745 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 265; `ORC-W5WUDRSRUF.e57ea1` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.67 J/mol (basis unstated)/K | 750 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 278; `ORC-2LZIABPICD.1aa487` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.47 J/mol (basis unstated)/K | 750 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 276; `ORC-4H4BCBKVON.ec82c8` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.17 J/mol (basis unstated)/K | 750 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 273; `ORC-CPVZZ4R25P.8b835d` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.11 J/mol (basis unstated)/K | 750 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 274; `ORC-CRC6IMVB2S.9eb058` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.41 J/mol (basis unstated)/K | 750 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 275; `ORC-DLG3OQL3JS.8450c0` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.37 J/mol (basis unstated)/K | 750 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 277; `ORC-PBIUNNCGHD.556fe5` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.11 J/mol (basis unstated)/K | 750 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 272; `ORC-SERNS33ZBA.da4e75` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.09 J/mol (basis unstated)/K | 750 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 279; `ORC-WQQ5EICHW4.3183a4` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.31 J/mol (basis unstated)/K | 750 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 271; `ORC-ZSR5GQA7JB.f0b2b9` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.81 J/mol (basis unstated)/K | 755 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 283; `ORC-376KHM3INZ.b59241` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.89 J/mol (basis unstated)/K | 755 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 282; `ORC-6EUXAM6HIH.cbdf17` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.27 J/mol (basis unstated)/K | 755 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 285; `ORC-6UBBYNGT3D.4688e2` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.87 J/mol (basis unstated)/K | 755 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 281; `ORC-BCBFTR66RL.fb915f` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.15 J/mol (basis unstated)/K | 755 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 288; `ORC-F5TGWCNKIW.efddab` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.51 J/mol (basis unstated)/K | 755 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 286; `ORC-JNGB7HVLIM.970cf2` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.55 J/mol (basis unstated)/K | 755 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 284; `ORC-U7YBZ6L6BL.b71710` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.25 J/mol (basis unstated)/K | 755 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 280; `ORC-X3YOZCVMFL.5e5511` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.49 J/mol (basis unstated)/K | 755 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 287; `ORC-YFBNBJDBD4.1267ad` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.33 J/mol (basis unstated)/K | 760 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 289; `ORC-52CUL5VCX3.6d9b7d` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.51 J/mol (basis unstated)/K | 760 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 294; `ORC-6OYPHRUY6Y.48fc57` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.11 J/mol (basis unstated)/K | 760 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 297; `ORC-GCDMIVMPOC.035ab1` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.21 J/mol (basis unstated)/K | 760 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 291; `ORC-HKCEQ6GV3M.ec9a1e` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.39 J/mol (basis unstated)/K | 760 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 295; `ORC-KWIBXKKOK6.dc6114` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.54 J/mol (basis unstated)/K | 760 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 296; `ORC-MCWOELV7R6.0dbbec` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.63 J/mol (basis unstated)/K | 760 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 293; `ORC-NB2AO44A3M.f4bbc8` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.77 J/mol (basis unstated)/K | 760 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 290; `ORC-NNPUVZNFJE.e9c2f8` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.97 J/mol (basis unstated)/K | 760 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 292; `ORC-SUEA6TPCX7.4666a5` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.59 J/mol (basis unstated)/K | 765 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 305; `ORC-37VGH2QQYC.5981fb` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.51 J/mol (basis unstated)/K | 765 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 303; `ORC-7ZMQQWI4RE.c2e546` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.05 J/mol (basis unstated)/K | 765 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 301; `ORC-EB7XAVHHIA.c89137` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.06 J/mol (basis unstated)/K | 765 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 306; `ORC-FYMUAU77QC.fc7ce7` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.3 J/mol (basis unstated)/K | 765 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 298; `ORC-IXUMNZCEKK.c88eef` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.97 J/mol (basis unstated)/K | 765 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 299; `ORC-N3ZX7LMKLN.d36fe3` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.33 J/mol (basis unstated)/K | 765 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 304; `ORC-RBWWBP3Q62.f69ec3` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.25 J/mol (basis unstated)/K | 765 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 300; `ORC-SAV4VSF4Q5.9dbc9c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.45 J/mol (basis unstated)/K | 765 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 302; `ORC-VY4RNKBLDY.92be13` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.09 J/mol (basis unstated)/K | 770 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 309; `ORC-2ET2P23HCJ.98fc9a` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.63 J/mol (basis unstated)/K | 770 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 313; `ORC-2L67MSGJHV.16eb89` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.2 J/mol (basis unstated)/K | 770 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 307; `ORC-6PITNQTECE.68179d` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.51 J/mol (basis unstated)/K | 770 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 311; `ORC-74NFM646AX.e40e21` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.87 J/mol (basis unstated)/K | 770 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 310; `ORC-MBAFHQCWO6.78fb76` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.37 J/mol (basis unstated)/K | 770 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 312; `ORC-N6CBOA7MM5.0a665b` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.45 J/mol (basis unstated)/K | 770 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 314; `ORC-NNSEZR5WLO.c660fe` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.11 J/mol (basis unstated)/K | 770 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 315; `ORC-OZMMSWZO32.c33629` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.81 J/mol (basis unstated)/K | 770 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 308; `ORC-P6HWB7DZ5M.031aa7` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.24 J/mol (basis unstated)/K | 775 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 323; `ORC-2YUFCDMZ4S.edbd1c` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.41 J/mol (basis unstated)/K | 775 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 321; `ORC-7ALCQC73W6.65b2bd` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.07 J/mol (basis unstated)/K | 775 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 317; `ORC-DJCNRUFBWV.c86c01` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.09 J/mol (basis unstated)/K | 775 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 324; `ORC-M437KRH4JU.7e67d0` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.47 J/mol (basis unstated)/K | 775 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 322; `ORC-NSZ4DDVQRX.db3ac6` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.15 J/mol (basis unstated)/K | 775 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 319; `ORC-QKIZF56M64.fc040e` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.03 J/mol (basis unstated)/K | 775 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 318; `ORC-SFKPYWAJEW.4cdbf9` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.25 J/mol (basis unstated)/K | 775 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 316; `ORC-TMQUATQF33.1f17fb` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.63 J/mol (basis unstated)/K | 775 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 320; `ORC-WDWDBWPQYE.ca15bd` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.19 J/mol (basis unstated)/K | 780 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 328; `ORC-2E6YWGARM5.08e4bc` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.13 J/mol (basis unstated)/K | 780 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 326; `ORC-AH35X74GMA.c90be3` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.33 J/mol (basis unstated)/K | 780 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 331; `ORC-EX7DVUO5LF.d1d667` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.17 J/mol (basis unstated)/K | 780 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 325; `ORC-EXJRB5O76T.440883` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.63 J/mol (basis unstated)/K | 780 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 330; `ORC-JM4CFQXFL4.23ebd0` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.06 J/mol (basis unstated)/K | 780 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 333; `ORC-ME5HUNMK72.f2e250` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.71 J/mol (basis unstated)/K | 780 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 329; `ORC-O3CAKJRNEJ.a98445` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.37 J/mol (basis unstated)/K | 780 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 327; `ORC-PKVF2AM7GG.868743` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.57 J/mol (basis unstated)/K | 780 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 332; `ORC-QVDNOWCNSF.ca46e4` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.51 J/mol (basis unstated)/K | 785 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 340; `ORC-6MPU63QV73.328884` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.09 J/mol (basis unstated)/K | 785 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 334; `ORC-7VRZK6XAC2.856c6a` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.93 J/mol (basis unstated)/K | 785 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 337; `ORC-C27J26RN24.9e615b` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.71 J/mol (basis unstated)/K | 785 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 338; `ORC-F2U7LOK3AF.9c3af5` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.09 J/mol (basis unstated)/K | 785 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 342; `ORC-HMK2O5FIYJ.40816c` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.43 J/mol (basis unstated)/K | 785 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 339; `ORC-MBXU3CTGXI.3950e2` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.21 J/mol (basis unstated)/K | 785 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 335; `ORC-MFLANK3LEE.57214d` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.54 J/mol (basis unstated)/K | 785 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 341; `ORC-O2IMDHHD3D.40ffcb` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.31 J/mol (basis unstated)/K | 785 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 336; `ORC-O7UCJXBEVP.2e5315` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.29 J/mol (basis unstated)/K | 790 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 350; `ORC-AYCQQOZAMO.3a0689` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.97 J/mol (basis unstated)/K | 790 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 344; `ORC-DZ3JAWFRGO.354f16` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.17 J/mol (basis unstated)/K | 790 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 343; `ORC-F2KFR2F5BC.45baab` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.51 J/mol (basis unstated)/K | 790 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 345; `ORC-KYLRNQNJ62.fd1bea` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.05 J/mol (basis unstated)/K | 790 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 351; `ORC-L24ZBCNTRA.b43650` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.41 J/mol (basis unstated)/K | 790 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 346; `ORC-LNA57JBINV.3da3ed` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.71 J/mol (basis unstated)/K | 790 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 347; `ORC-LYSIQDROND.a7e908` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.43 J/mol (basis unstated)/K | 790 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 349; `ORC-MZQQLIUKAC.e5a488` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.47 J/mol (basis unstated)/K | 790 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 348; `ORC-SICPVBDFN4.602ccc` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.17 J/mol (basis unstated)/K | 795 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 353; `ORC-5IZ7BVYCQT.499214` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.51 J/mol (basis unstated)/K | 795 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 358; `ORC-7T63UQJSJJ.bf9d66` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.83 J/mol (basis unstated)/K | 795 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 356; `ORC-BQYUR6Q7OM.ed9609` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.01 J/mol (basis unstated)/K | 795 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 360; `ORC-GMHC5DXCQR.7b1295` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.39 J/mol (basis unstated)/K | 795 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 354; `ORC-GUOLUCLO2X.8b54ad` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.18 J/mol (basis unstated)/K | 795 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 352; `ORC-I4IE776XHG.7545ac` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.21 J/mol (basis unstated)/K | 795 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 359; `ORC-IBZKXMZUW7.057d71` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.29 J/mol (basis unstated)/K | 795 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 355; `ORC-LRBL765HPK.f66b49` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.63 J/mol (basis unstated)/K | 795 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 357; `ORC-TYFCWI4JIG.820981` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.07 J/mol (basis unstated)/K | 800 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 365; `ORC-B5RBIV2T7J.c2884a` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.37 J/mol (basis unstated)/K | 800 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 364; `ORC-CQGQSD663D.056edf` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.81 J/mol (basis unstated)/K | 800 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 367; `ORC-GEAGPWYE5W.813805` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.43 J/mol (basis unstated)/K | 800 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 363; `ORC-HJ6K4CBJFZ.85964e` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.26 J/mol (basis unstated)/K | 800 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 361; `ORC-JIRTQH7NEN.a3e336` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.49 J/mol (basis unstated)/K | 800 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 366; `ORC-KV2JFNDFEI.7a150a` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.11 J/mol (basis unstated)/K | 800 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 368; `ORC-P5BWILBU3D.3df02c` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.97 J/mol (basis unstated)/K | 800 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 362; `ORC-Q3Q7LOYOEM.2e56ca` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.03 J/mol (basis unstated)/K | 800 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 369; `ORC-UO75IVSTDK.c1539f` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.27 J/mol (basis unstated)/K | 805 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 372; `ORC-2QHSQMXIUH.a9b6d8` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.67 J/mol (basis unstated)/K | 805 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 375; `ORC-AEAL34OZOY.2f6f6f` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.89 J/mol (basis unstated)/K | 805 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 374; `ORC-AP7CSXOKWX.020c1d` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.22 J/mol (basis unstated)/K | 805 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 370; `ORC-EKGMHPG7DD.3791d3` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.23 J/mol (basis unstated)/K | 805 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 371; `ORC-IAAIPLTLEH.85f906` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.07 J/mol (basis unstated)/K | 805 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 377; `ORC-L3RPUKVIXW.f8d90c` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.81 J/mol (basis unstated)/K | 805 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 376; `ORC-PPKURO2BVA.57e41e` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.01 J/mol (basis unstated)/K | 805 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 378; `ORC-U5VDO4N35W.1b2086` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.11 J/mol (basis unstated)/K | 805 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 373; `ORC-XDTM52VH6D.a780ba` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.13 J/mol (basis unstated)/K | 810 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 379; `ORC-26IXTNC6VQ.5f8c66` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.71 J/mol (basis unstated)/K | 810 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 383; `ORC-DNYZVEKLM5.802fcd` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.95 J/mol (basis unstated)/K | 810 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 387; `ORC-ETBIQSCF6W.95abec` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.51 J/mol (basis unstated)/K | 810 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 381; `ORC-IB2KCZHKFK.0d3c58` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.23 J/mol (basis unstated)/K | 810 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 380; `ORC-NQPKMP4YRH.1ddeef` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.21 J/mol (basis unstated)/K | 810 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 386; `ORC-OFM225E2BI.432b51` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.51 J/mol (basis unstated)/K | 810 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 384; `ORC-QHQ4SSS2JD.94a131` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.23 J/mol (basis unstated)/K | 810 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 382; `ORC-RO2QHW5NRI.e8fbd1` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.97 J/mol (basis unstated)/K | 810 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 385; `ORC-WEN5FHFESN.19351e` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.83 J/mol (basis unstated)/K | 815 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 394; `ORC-7MNWWXRTQ5.93c8bb` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.08 J/mol (basis unstated)/K | 815 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 388; `ORC-A23NZKINJW.aab60a` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.79 J/mol (basis unstated)/K | 815 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 393; `ORC-BGNVO3KNQW.4f7de5` |  |
| Heat capacity; _printed: Cp (exp)_ | 20.98 J/mol (basis unstated)/K | 815 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 396; `ORC-BS2HHDFSPE.108fa8` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.17 J/mol (basis unstated)/K | 815 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 395; `ORC-FICTTXXCEH.84ac9a` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.41 J/mol (basis unstated)/K | 815 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 391; `ORC-TRDJ6LKSVK.c21575` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.93 J/mol (basis unstated)/K | 815 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 392; `ORC-U7YECYW4HJ.32ff62` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.33 J/mol (basis unstated)/K | 815 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 390; `ORC-UV2IJ2DHBF.97f6de` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.34 J/mol (basis unstated)/K | 815 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 389; `ORC-VOEI2XVMRQ.8a1252` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.07 J/mol (basis unstated)/K | 820 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 398; `ORC-2HUS4JWVQD.0939d0` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.55 J/mol (basis unstated)/K | 820 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 400; `ORC-BEHUHAEJYZ.e81ad9` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.1 J/mol (basis unstated)/K | 820 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 397; `ORC-EOSR26PLDK.132bab` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.01 J/mol (basis unstated)/K | 820 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 405; `ORC-FDIB2RVY2E.5b10a6` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.91 J/mol (basis unstated)/K | 820 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 402; `ORC-KEHGOFHIIZ.83be0f` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.01 J/mol (basis unstated)/K | 820 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 404; `ORC-N3EHTKYWWM.d87c88` |  |
| Heat capacity; _printed: Cp (exp)_ | 33.05 J/mol (basis unstated)/K | 820 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 403; `ORC-O3V6SRF7FJ.f521db` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.13 J/mol (basis unstated)/K | 820 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 401; `ORC-O5UEYHX3K4.4c0e05` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.55 J/mol (basis unstated)/K | 820 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 399; `ORC-W7XRZVNXB3.682cce` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.41 J/mol (basis unstated)/K | 825 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 408; `ORC-27HMEFK4CP.d1ae72` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.95 J/mol (basis unstated)/K | 825 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 414; `ORC-54ENUF5NZH.301f4b` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.05 J/mol (basis unstated)/K | 825 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 406; `ORC-6DQQDBOADO.ebf7bc` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.79 J/mol (basis unstated)/K | 825 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 411; `ORC-7247TTEDV3.de2bae` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.93 J/mol (basis unstated)/K | 825 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 413; `ORC-BYEMM5ANGY.1f060c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.61 J/mol (basis unstated)/K | 825 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 409; `ORC-ITGGV4BQTT.63d5b1` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.81 J/mol (basis unstated)/K | 825 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 407; `ORC-PC7YSRGELH.8613c3` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.11 J/mol (basis unstated)/K | 825 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 410; `ORC-PPFAKI3QYY.aac053` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.95 J/mol (basis unstated)/K | 825 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 412; `ORC-V2VLDLVF3K.43331d` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.79 J/mol (basis unstated)/K | 830 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 416; `ORC-4KHHEVK3MC.a8e003` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.88 J/mol (basis unstated)/K | 830 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 422; `ORC-7K46NIAK5T.305d83` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.51 J/mol (basis unstated)/K | 830 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 421; `ORC-EMQFMHYIKG.93b909` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.93 J/mol (basis unstated)/K | 830 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 419; `ORC-FO2WVEXMKS.ce174e` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.95 J/mol (basis unstated)/K | 830 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 420; `ORC-H2IL4MAZZY.559f90` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.89 J/mol (basis unstated)/K | 830 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 423; `ORC-JDZCX4WO6F.a6d76e` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.37 J/mol (basis unstated)/K | 830 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 417; `ORC-OS6BSSEBLS.71f804` |  |
| Heat capacity; _printed: Cp (exp)_ | 27 J/mol (basis unstated)/K | 830 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 415; `ORC-QN3LZDF2CJ.f39081` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.49 J/mol (basis unstated)/K | 830 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 418; `ORC-YDZMKGUOFA.8ffd3f` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.53 J/mol (basis unstated)/K | 835 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 427; `ORC-2BYEUDRKGC.a9dd35` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.83 J/mol (basis unstated)/K | 835 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 429; `ORC-6W2EYSWNT7.bab692` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.75 J/mol (basis unstated)/K | 835 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 431; `ORC-C6UWHLLRSL.7e124d` |  |
| Heat capacity; _printed: Cp (exp)_ | 26.96 J/mol (basis unstated)/K | 835 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 424; `ORC-DLIJ5CMAJI.2a9adc` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.03 J/mol (basis unstated)/K | 835 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 425; `ORC-FUFQD4V6PL.55ac5c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.51 J/mol (basis unstated)/K | 835 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 426; `ORC-IZDCBBH3L2.48d1a7` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.89 J/mol (basis unstated)/K | 835 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 432; `ORC-JUM2TBFO2Y.7b2cf6` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.19 J/mol (basis unstated)/K | 835 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 428; `ORC-QD3FRLE4WO.3af860` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.29 J/mol (basis unstated)/K | 835 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 430; `ORC-UIEUIVWJJW.dd2549` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.91 J/mol (basis unstated)/K | 840 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 441; `ORC-CJEVEKIT23.a10347` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.81 J/mol (basis unstated)/K | 840 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 440; `ORC-DNK2IPSNMD.a44dda` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.33 J/mol (basis unstated)/K | 840 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 435; `ORC-GLYHVTMKZY.47e966` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.07 J/mol (basis unstated)/K | 840 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 438; `ORC-JH5EWDIAJ3.36f2c7` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.97 J/mol (basis unstated)/K | 840 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 437; `ORC-JNZKPJ4LB2.5995a2` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.99 J/mol (basis unstated)/K | 840 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 434; `ORC-K43B6CBSBT.058423` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.65 J/mol (basis unstated)/K | 840 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 439; `ORC-O6RV5PN6GW.e55de4` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.01 J/mol (basis unstated)/K | 840 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 433; `ORC-UFBQIZGTR5.056ee1` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.77 J/mol (basis unstated)/K | 840 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 436; `ORC-YYSC5FNQVT.df5d06` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.15 J/mol (basis unstated)/K | 845 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 446; `ORC-44UFB7PU4C.950a33` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.03 J/mol (basis unstated)/K | 845 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 442; `ORC-47OIDVN7FL.5607d5` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.83 J/mol (basis unstated)/K | 845 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 450; `ORC-5KLYIR4ZSA.cfc41b` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.71 J/mol (basis unstated)/K | 845 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 449; `ORC-754WKOVAPP.6af572` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.13 J/mol (basis unstated)/K | 845 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 443; `ORC-CALK7GOCLK.e7124d` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.03 J/mol (basis unstated)/K | 845 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 448; `ORC-COPFCAVERT.88adb9` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.37 J/mol (basis unstated)/K | 845 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 444; `ORC-N537A545PH.7b8dd1` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.81 J/mol (basis unstated)/K | 845 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 445; `ORC-UD55KADB5L.4d9c60` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.13 J/mol (basis unstated)/K | 845 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 447; `ORC-XY7ACPE53N.80b090` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.13 J/mol (basis unstated)/K | 850 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 451; `ORC-2WWZPE6X2I.fd4f28` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.19 J/mol (basis unstated)/K | 850 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 455; `ORC-3ESSXU7QPF.25c83e` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.57 J/mol (basis unstated)/K | 850 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 457; `ORC-4PGKGO32DJ.bc7867` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.83 J/mol (basis unstated)/K | 850 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 456; `ORC-GAZNKXG6MR.60ab4c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.73 J/mol (basis unstated)/K | 850 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 454; `ORC-RLPBZ6BJP3.06eb30` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.91 J/mol (basis unstated)/K | 850 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 453; `ORC-TNOOEXFF5M.05891b` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.86 J/mol (basis unstated)/K | 850 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 459; `ORC-TUUPVNF2HM.7788f2` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.05 J/mol (basis unstated)/K | 850 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 452; `ORC-Z44SVUM36F.2015cf` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.65 J/mol (basis unstated)/K | 850 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 458; `ORC-ZRJQYZUE46.0ea139` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.83 J/mol (basis unstated)/K | 855 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 468; `ORC-6K6NJDZA72.efaf27` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.91 J/mol (basis unstated)/K | 855 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 461; `ORC-6VTOLVTBV2.852fb6` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.83 J/mol (basis unstated)/K | 855 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 462; `ORC-72V2MVVIHI.6fd60e` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.97 J/mol (basis unstated)/K | 855 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 464; `ORC-GEDJIAO37S.dec3df` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.53 J/mol (basis unstated)/K | 855 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 463; `ORC-GLRFNRASE6.363314` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.01 J/mol (basis unstated)/K | 855 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 460; `ORC-IKJH6UZF3E.17dcf9` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.03 J/mol (basis unstated)/K | 855 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 465; `ORC-JVX5IUEIJ3.dc07bc` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.65 J/mol (basis unstated)/K | 855 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 467; `ORC-KH7PQEEYX5.606952` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.63 J/mol (basis unstated)/K | 855 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 466; `ORC-WVLALXQHYW.861795` |  |
| Heat capacity; _printed: Cp (exp)_ | 26.93 J/mol (basis unstated)/K | 860 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 469; `ORC-D6U2EXW7H6.e4070f` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.49 J/mol (basis unstated)/K | 860 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 471; `ORC-HVKZMRKHKW.4d11a4` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.47 J/mol (basis unstated)/K | 860 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 475; `ORC-KVLIQIEIOV.29ed8c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.49 J/mol (basis unstated)/K | 860 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 472; `ORC-MV63FVD2XB.efeccb` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.79 J/mol (basis unstated)/K | 860 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 477; `ORC-NY5AFQ3JO7.3c9b3f` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.51 J/mol (basis unstated)/K | 860 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 474; `ORC-P5SY6QODMO.e3ddb6` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.01 J/mol (basis unstated)/K | 860 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 470; `ORC-PEJFS7Z3BA.b41b05` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.61 J/mol (basis unstated)/K | 860 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 476; `ORC-USXBADZU3U.a3ea2d` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.11 J/mol (basis unstated)/K | 860 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 473; `ORC-WW6QRW2J3S.ab14b6` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.45 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 1; `ORC-2CPVFHHKT2.afd572` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.41 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 480; `ORC-B2433JGY65.2a784f` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.33 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 481; `ORC-E4AW7DGAXL.a6f042` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.93 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 482; `ORC-FXBR5YUZKM.396bf1` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.07 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 483; `ORC-HI5Z6SUBR6.4fc556` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.49 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 484; `ORC-JM5KWQYWBV.059c3d` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.19 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 3; `ORC-JZW7HEKIFX.4220b3` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.73 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 7; `ORC-LKOUBAT7DT.0490e5` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.89 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 479; `ORC-MRMXEJ7IY4.a1351b` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.38 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 8; `ORC-MRYO7NHTMM.352812` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.81 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 486; `ORC-OI3M3SOB42.740838` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.56 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 485; `ORC-OKDHLNV56V.1d1a77` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.2 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 2; `ORC-RDGOGKZ63P.5e8679` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.53 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 5; `ORC-UXVC6EELWD.edbaa4` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.17 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 6; `ORC-VYXJAF3LP7.d2747d` |  |
| Heat capacity; _printed: Cp (exp)_ | 26.93 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 478; `ORC-XEBETS4E5Y.89d30e` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.67 J/mol (basis unstated)/K | 865 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 4; `ORC-YVTAPP67LN.e540bc` |  |
| Heat capacity; _printed: Cp (exp)_ | 32.23 J/mol (basis unstated)/K | 866 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 9; `ORC-CLVP5K4374.7ecf70` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.43 J/mol (basis unstated)/K | 866 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 12; `ORC-F6S5WFZ56W.3c1001` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.92 J/mol (basis unstated)/K | 866 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 13; `ORC-FWDGJAENJY.b884cd` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.93 J/mol (basis unstated)/K | 866 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 15; `ORC-L3G2MJB5GD.58e9da` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.53 J/mol (basis unstated)/K | 866 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 11; `ORC-LP7WYP2KDL.b3a9d7` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.53 J/mol (basis unstated)/K | 866 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 16; `ORC-VRJL4H3Z4K.03ab03` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.64 J/mol (basis unstated)/K | 866 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 14; `ORC-WSJ27NAYXJ.12d8b6` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.77 J/mol (basis unstated)/K | 866 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 10; `ORC-YMC2YUFFGS.05ba22` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.85 J/mol (basis unstated)/K | 867 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 22; `ORC-BMZMSDNDTQ.3db95c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.53 J/mol (basis unstated)/K | 867 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 20; `ORC-EMESFDHKG4.96854d` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.79 J/mol (basis unstated)/K | 867 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 19; `ORC-EUDTMBWKME.570320` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.9 J/mol (basis unstated)/K | 867 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 24; `ORC-GOL44BBYJL.ac9d6b` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.62 J/mol (basis unstated)/K | 867 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 21; `ORC-LLTXFGRQFP.9bb27d` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.6 J/mol (basis unstated)/K | 867 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 23; `ORC-PGHWPKCEDM.1166d6` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.23 J/mol (basis unstated)/K | 867 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 18; `ORC-T6V4VGWGC3.695bfe` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.55 J/mol (basis unstated)/K | 867 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 17; `ORC-YOELAI7OCM.b64124` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.36 J/mol (basis unstated)/K | 868 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 27; `ORC-H7VYIGE4ED.d80e5a` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.78 J/mol (basis unstated)/K | 868 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 25; `ORC-HPZJYQBZ6G.03f416` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.8 J/mol (basis unstated)/K | 868 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 32; `ORC-L3UVZRPSQU.f9538e` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.96 J/mol (basis unstated)/K | 868 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 28; `ORC-PNOZNMFGS6.2b581e` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.48 J/mol (basis unstated)/K | 868 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 30; `ORC-RLI4T4I45R.40d8c4` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.49 J/mol (basis unstated)/K | 868 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 31; `ORC-RURA4PMKO3.a9978c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.4 J/mol (basis unstated)/K | 868 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 29; `ORC-X3WQPFFVJQ.1faef0` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.64 J/mol (basis unstated)/K | 868 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 26; `ORC-ZMLBCHGLN3.74a45b` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.12 J/mol (basis unstated)/K | 869 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 33; `ORC-46XP2RBLEZ.745bbf` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.16 J/mol (basis unstated)/K | 869 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 39; `ORC-4C447BFFDS.db8837` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.25 J/mol (basis unstated)/K | 869 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 34; `ORC-CXZHRY666Y.9fc900` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.25 J/mol (basis unstated)/K | 869 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 35; `ORC-DL2HNIW6GO.571b51` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.72 J/mol (basis unstated)/K | 869 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 38; `ORC-MBA7HUE6V6.b18c4e` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.11 J/mol (basis unstated)/K | 869 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 40; `ORC-OI4ZHLP5HH.ebe87d` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.27 J/mol (basis unstated)/K | 869 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 36; `ORC-TN2PO27AB3.a3396f` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.07 J/mol (basis unstated)/K | 869 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 37; `ORC-YTLUBI5X7F.0f2c73` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.88 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 43; `ORC-4FXZLXYGG2.51e5b7` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.29 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 489; `ORC-57CYCHMREN.b189ea` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.83 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 495; `ORC-ASO7ZYUAXC.84c134` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.92 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 48; `ORC-H4IILUB4DS.0f639e` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.69 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 490; `ORC-HLPY6Y6MQK.eac9ae` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.69 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 44; `ORC-HUMEQYWA7M.24e2e3` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.51 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 493; `ORC-MEBSGDUVI3.1a8514` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.95 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 45; `ORC-MH5W3Y44K4.4ca462` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.71 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 491; `ORC-RMH5O4U3XU.54c515` |  |
| Heat capacity; _printed: Cp (exp)_ | 26.89 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 487; `ORC-RR2MZZYO26.1be14b` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.08 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 41; `ORC-RZY6HFZKDG.97490f` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.95 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 488; `ORC-TDYYZD3EEQ.d54c68` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.19 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 492; `ORC-U6O27ARFG4.b17fb5` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.85 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 42; `ORC-UEL7WFGRXK.18dd59` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.59 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 494; `ORC-UOLUNDOFFP.00cfa0` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.69 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 47; `ORC-WE4PI3E22A.3ed21f` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.07 J/mol (basis unstated)/K | 870 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 46; `ORC-X5VDOOWLKU.272631` |  |
| Heat capacity; _printed: Cp (exp)_ | 31.12 J/mol (basis unstated)/K | 871 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 55; `ORC-3G7XVFKGAZ.a77073` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.85 J/mol (basis unstated)/K | 871 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 54; `ORC-4MPXK2D5KW.c4e856` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.48 J/mol (basis unstated)/K | 871 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 56; `ORC-6ZQWCFYGS4.53c2c3` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.51 J/mol (basis unstated)/K | 871 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 51; `ORC-BFDOOXD6LH.3c614d` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.38 J/mol (basis unstated)/K | 871 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 52; `ORC-G4N5LYTMLZ.c5238c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.54 J/mol (basis unstated)/K | 871 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 49; `ORC-S4INV3SPWK.de519b` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.2 J/mol (basis unstated)/K | 871 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 50; `ORC-WXZADRR33V.635afd` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.6 J/mol (basis unstated)/K | 871 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 53; `ORC-Y45VXJNVC4.b68ed3` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.55 J/mol (basis unstated)/K | 872 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 64; `ORC-67HL2QF7U5.6ca39f` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.78 J/mol (basis unstated)/K | 872 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 58; `ORC-AOJBEXJVRW.e1beb3` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.25 J/mol (basis unstated)/K | 872 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 63; `ORC-B2SG3FRRTC.e8193d` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.6 J/mol (basis unstated)/K | 872 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 62; `ORC-JYA5Q432XS.70b9e3` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.18 J/mol (basis unstated)/K | 872 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 59; `ORC-K53NS4HQUZ.b73e45` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.66 J/mol (basis unstated)/K | 872 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 57; `ORC-NOZU2RN4XN.8679f3` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.95 J/mol (basis unstated)/K | 872 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 61; `ORC-QFJG4IK6AI.1900de` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.64 J/mol (basis unstated)/K | 872 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 60; `ORC-TOBASJAQVB.11b924` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.66 J/mol (basis unstated)/K | 873 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 65; `ORC-3KUH2GTPXL.bb36f9` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.24 J/mol (basis unstated)/K | 873 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 70; `ORC-5MXNLEAC7V.2a10f8` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.72 J/mol (basis unstated)/K | 873 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 69; `ORC-67UHQL5JFA.26af53` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.32 J/mol (basis unstated)/K | 873 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 72; `ORC-H25NTYAXQX.f57eb5` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.47 J/mol (basis unstated)/K | 873 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 71; `ORC-LTTIR76WRL.efadb9` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.85 J/mol (basis unstated)/K | 873 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 68; `ORC-NCNVRMREVL.24f06c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.39 J/mol (basis unstated)/K | 873 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 66; `ORC-TSFKY6ZZ6U.41a73f` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.94 J/mol (basis unstated)/K | 873 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 67; `ORC-XBWQUVEHZV.f7de65` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.29 J/mol (basis unstated)/K | 874 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 73; `ORC-2VDSBRHNDR.13c64d` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.41 J/mol (basis unstated)/K | 874 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 74; `ORC-D2OM5LXLM5.7ee48e` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.34 J/mol (basis unstated)/K | 874 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 79; `ORC-EEDTD36FYA.278e1c` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.01 J/mol (basis unstated)/K | 874 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 77; `ORC-GBCQ34Z44N.f82ec5` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.05 J/mol (basis unstated)/K | 874 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 76; `ORC-JVCWMYZZUK.91d2ec` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.7 J/mol (basis unstated)/K | 874 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 78; `ORC-O3X2CWBTU3.35e042` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.19 J/mol (basis unstated)/K | 874 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 80; `ORC-UIFXZ5BRAE.651ed7` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.85 J/mol (basis unstated)/K | 874 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 75; `ORC-V6QF3GEL6T.778eb8` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.29 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 501; `ORC-53Z3ESWUS6.f01af6` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.8 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 504; `ORC-5ZAX7FK45C.ad88d8` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.39 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 88; `ORC-6LO54UHJQW.e66390` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.49 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 85; `ORC-7P7O3N7AJH.06e734` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.33 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 498; `ORC-CPLSCXQSTM.a8c20b` |  |
| Heat capacity; _printed: Cp (exp)_ | 26.8 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 496; `ORC-DFKY7FSZHY.7f5ed1` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.14 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 86; `ORC-DISECRDZVL.eabc71` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.96 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 497; `ORC-GNFALGFFMX.b96032` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.49 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 83; `ORC-H3GLEU3JVA.e17885` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.93 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 499; `ORC-M3TNRP4YS6.cc4e28` |  |
| Heat capacity; _printed: Cp (exp)_ | 30.03 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 500; `ORC-MDHRJPTCF7.57e1e9` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.25 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 87; `ORC-PKRHYRNNRS.637c6a` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.57 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 503; `ORC-PXV43PCKNK.3b2cf3` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.61 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 84; `ORC-RPOITFUEEP.cfe1ca` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.18 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 82; `ORC-YJN4GKO7IR.828459` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.29 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 502; `ORC-YOH6VYSZFS.347b96` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.72 J/mol (basis unstated)/K | 875 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 81; `ORC-ZX5RDHMTSD.47e677` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.72 J/mol (basis unstated)/K | 876 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 90; `ORC-54KYTVQWBI.3fdde3` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.92 J/mol (basis unstated)/K | 876 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 91; `ORC-7EO4MSRL4V.15699f` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.33 J/mol (basis unstated)/K | 876 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 95; `ORC-EONYTSAAIB.ddff14` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.82 J/mol (basis unstated)/K | 876 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 94; `ORC-F77S5MCKK2.877d03` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.1 J/mol (basis unstated)/K | 876 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 96; `ORC-HQRYG3X7IZ.a58ed0` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.93 J/mol (basis unstated)/K | 876 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 93; `ORC-TGPQQMJQX4.68929e` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.12 J/mol (basis unstated)/K | 876 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 92; `ORC-WTVRH43NQP.ed2545` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.39 J/mol (basis unstated)/K | 876 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 89; `ORC-YKZONXQDLY.fd25dc` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.33 J/mol (basis unstated)/K | 877 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 99; `ORC-4C5RCB4BCX.665fc6` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.69 J/mol (basis unstated)/K | 877 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 97; `ORC-6W2CSI3M5U.46a8c2` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.47 J/mol (basis unstated)/K | 877 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 100; `ORC-JRSUBWZPZD.3b9792` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.22 J/mol (basis unstated)/K | 877 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 98; `ORC-L2LOGOLECT.70fe5c` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.9 J/mol (basis unstated)/K | 877 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 102; `ORC-PP6FWAEH7F.e960cb` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.33 J/mol (basis unstated)/K | 877 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 101; `ORC-QGXGK2UAPZ.9a6b4c` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.65 J/mol (basis unstated)/K | 877 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 103; `ORC-UFV2BYHACD.a60d6f` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.32 J/mol (basis unstated)/K | 877 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 104; `ORC-Z22MYBXNVA.6190ab` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.92 J/mol (basis unstated)/K | 878 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 111; `ORC-7FEEAZTVES.2e2cad` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.71 J/mol (basis unstated)/K | 878 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 105; `ORC-DPPDWFYC6J.3e5e1c` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.72 J/mol (basis unstated)/K | 878 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 109; `ORC-G5J3X7VOU6.d1a01b` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.4 J/mol (basis unstated)/K | 878 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 112; `ORC-GGWLHEHRCL.17a205` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.74 J/mol (basis unstated)/K | 878 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 107; `ORC-KOYDEWYQIS.d1df9e` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.04 J/mol (basis unstated)/K | 878 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 110; `ORC-PRS2K3YKA6.622d01` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.36 J/mol (basis unstated)/K | 878 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 108; `ORC-TYNUI3WTNI.515cb9` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.5 J/mol (basis unstated)/K | 878 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 106; `ORC-YGE2TSDHJT.ad6693` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.25 J/mol (basis unstated)/K | 879 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 120; `ORC-4RASZXZUY7.e8484f` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.82 J/mol (basis unstated)/K | 879 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 114; `ORC-BQERCR5FQE.0ae317` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.05 J/mol (basis unstated)/K | 879 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 119; `ORC-ERTBPUEQRS.720782` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.79 J/mol (basis unstated)/K | 879 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 117; `ORC-GJM3XT5TJS.22faca` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.57 J/mol (basis unstated)/K | 879 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 118; `ORC-J32LANNDCN.7bc7d4` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.88 J/mol (basis unstated)/K | 879 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 113; `ORC-LZ667DO2DW.1c7b94` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.01 J/mol (basis unstated)/K | 879 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 115; `ORC-PCPFAIXA56.83ad6d` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.92 J/mol (basis unstated)/K | 879 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 116; `ORC-XDOISO6D4P.c36fd7` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.5 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 123; `ORC-2WKWPFFJRY.5df72e` |  |
| Heat capacity; _printed: Cp (exp)_ | 26.87 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 505; `ORC-7C6UBVE2L5.35c058` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.47 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 511; `ORC-A7QVJNK2TF.d98745` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.25 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 507; `ORC-AO7OZL2IDE.cdd6ae` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.2 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 124; `ORC-AU5PCR3RPH.b60a86` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.71 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 125; `ORC-AWUBWDCUW2.0a73ae` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.99 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 509; `ORC-D2JD4ED5CN.427445` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.73 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 508; `ORC-DLLKZGTBUM.67d53d` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.15 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 510; `ORC-DXPH7A4TSO.dd6aa7` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.77 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 513; `ORC-IEVJLFGL2F.4102bc` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.34 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 126; `ORC-ME2UOW6DRR.ddc35a` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.54 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 122; `ORC-OUCVUFONCL.b7aeae` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.68 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 127; `ORC-TDRNF5JSHN.a45f50` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.87 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 506; `ORC-W7CIIJNMAH.71da36` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.08 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 128; `ORC-XX5EESLQB7.26b665` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.07 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 121; `ORC-ZMKGJY7AH5.40b2de` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.52 J/mol (basis unstated)/K | 880 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 512; `ORC-ZTTQ25PROZ.678833` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.88 J/mol (basis unstated)/K | 881 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 136; `ORC-BBWJITCWX2.bb9fcd` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.61 J/mol (basis unstated)/K | 881 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 129; `ORC-FTSX5T5PK6.e5bb94` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.63 J/mol (basis unstated)/K | 881 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 130; `ORC-HUKECQUAVQ.681e62` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.24 J/mol (basis unstated)/K | 881 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 135; `ORC-LWNVET6QG6.3e6640` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.1 J/mol (basis unstated)/K | 881 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 134; `ORC-LYA5FFA3L2.63b829` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.6 J/mol (basis unstated)/K | 881 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 131; `ORC-MZMAMJGKKV.cbfb2a` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.07 J/mol (basis unstated)/K | 881 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 133; `ORC-SSHJ6NYP2P.0fb5ae` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.07 J/mol (basis unstated)/K | 881 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 132; `ORC-TX5MF2GQPQ.37407c` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.89 J/mol (basis unstated)/K | 882 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 142; `ORC-3HUHVGBVBK.0ff4a9` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.67 J/mol (basis unstated)/K | 882 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 139; `ORC-APRLYM34CY.cc4971` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.9 J/mol (basis unstated)/K | 882 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 140; `ORC-AXD2Q3RZHB.2c9890` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.88 J/mol (basis unstated)/K | 882 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 141; `ORC-FNHOP2KSMC.c3ccd6` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.26 J/mol (basis unstated)/K | 882 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 144; `ORC-GMQDTDDWWI.732a9e` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.11 J/mol (basis unstated)/K | 882 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 143; `ORC-P6GBDERTFY.7ef49c` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.36 J/mol (basis unstated)/K | 882 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 137; `ORC-SORBZENEDN.94b53e` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.8 J/mol (basis unstated)/K | 882 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 138; `ORC-VVOMUDW7FW.250fd7` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.41 J/mol (basis unstated)/K | 883 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 152; `ORC-6RD6OYTJNS.d3da2e` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.92 J/mol (basis unstated)/K | 883 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 151; `ORC-BCMW5OKCN2.03d206` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.62 J/mol (basis unstated)/K | 883 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 147; `ORC-KOEIQMP466.2af7cd` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.14 J/mol (basis unstated)/K | 883 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 145; `ORC-MH2JGIOXKS.e82df3` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.57 J/mol (basis unstated)/K | 883 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 148; `ORC-QAIR6AMDJ6.f4d8f4` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.9 J/mol (basis unstated)/K | 883 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 146; `ORC-U7M7L5UTQE.2976fe` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.8 J/mol (basis unstated)/K | 883 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 149; `ORC-WALG5DCGWW.561b37` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.11 J/mol (basis unstated)/K | 883 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 150; `ORC-X4OZ6GBPO7.1b0901` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.9 J/mol (basis unstated)/K | 884 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 156; `ORC-55NOKR5NWH.18e09a` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.9 J/mol (basis unstated)/K | 884 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 155; `ORC-IBHU7UXA7X.31ae99` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.19 J/mol (basis unstated)/K | 884 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 159; `ORC-JLI3FGS5Z7.8df2ec` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.66 J/mol (basis unstated)/K | 884 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 157; `ORC-OKBCV7PGX6.17f5b1` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.17 J/mol (basis unstated)/K | 884 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 160; `ORC-Q32JQ34QIY.c13978` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.23 J/mol (basis unstated)/K | 884 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 154; `ORC-Q74T6AIGFD.ed9b6b` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.29 J/mol (basis unstated)/K | 884 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 153; `ORC-UVBYRSANDU.358200` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.77 J/mol (basis unstated)/K | 884 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 158; `ORC-YAEQMNTUYQ.b69b6c` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.75 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 163; `ORC-3C3FPKXHSN.519443` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.29 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 516; `ORC-44U4AIW2GI.7d73cd` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.39 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 520; `ORC-6AOGE2YFRH.959b6b` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.55 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.46, Pb 0.54_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 165; `ORC-AA7F5OP6EA.c542f5` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.41 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.52, Pb 0.48_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 162; `ORC-EVW6Q6XZSW.9fe633` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.94 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 518; `ORC-GNMCTL6KD5.5df605` |  |
| Heat capacity; _printed: Cp (exp)_ | 26.81 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 514; `ORC-GSD2C2RYGX.65b730` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.92 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.54, Pb 0.46_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 161; `ORC-ICFU4ET6NL.53dcb1` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.07 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 168; `ORC-J26NYQT6HR.a05a07` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.83 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 515; `ORC-K6SMEGLZO3.8321e9` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.99 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.44, Pb 0.56_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 166; `ORC-KQ64FAQDGF.e6d3fe` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.49 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.48, Pb 0.52_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 164; `ORC-KVAA6HGBUC.b129d3` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.77 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 517; `ORC-OL2DO3H7QF.530adc` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.11 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 519; `ORC-QSBPWI6GST.944213` |  |
| Heat capacity; _printed: Cp (exp)_ | 28 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.42, Pb 0.58_ | experimental | [2] Mathon 1996 | Table 4, p. 6, row 167; `ORC-SIOHVTY4SG.3d543e` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.74 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 522; `ORC-VY7DHR4JWN.b885b6` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.55 J/mol (basis unstated)/K | 885 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 521; `ORC-WWGV66Y53M.b7a03f` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.61 J/mol (basis unstated)/K | 890 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 526; `ORC-37ARAD2YAK.19ce7a` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.91 J/mol (basis unstated)/K | 890 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 527; `ORC-6LGUZFC67T.7aea9b` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.78 J/mol (basis unstated)/K | 890 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 524; `ORC-7KJW2SQDUX.e2b170` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.47 J/mol (basis unstated)/K | 890 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 530; `ORC-CUZHGO4OPB.ae3d0c` |  |
| Heat capacity; _printed: Cp (exp)_ | 26.78 J/mol (basis unstated)/K | 890 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 523; `ORC-JJHVFGTEGQ.c9b9e1` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.28 J/mol (basis unstated)/K | 890 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 525; `ORC-SADY7DS5T6.45d645` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.71 J/mol (basis unstated)/K | 890 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 531; `ORC-US5UHZKWAZ.39704e` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.23 J/mol (basis unstated)/K | 890 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 529; `ORC-VIZNQ3KFZC.27e3ff` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.07 J/mol (basis unstated)/K | 890 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 528; `ORC-YO6ES2DLDQ.2fb13e` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.19 J/mol (basis unstated)/K | 895 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 534; `ORC-25OQ5VF3SS.051760` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.68 J/mol (basis unstated)/K | 895 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 540; `ORC-4DOFROOLNW.f38bf2` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.17 J/mol (basis unstated)/K | 895 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 537; `ORC-F5H4PCU6MD.15852e` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.51 J/mol (basis unstated)/K | 895 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 539; `ORC-H3DYG332PR.f8ff99` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.51 J/mol (basis unstated)/K | 895 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 535; `ORC-OLH7JQTGNL.ee4b72` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.79 J/mol (basis unstated)/K | 895 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 533; `ORC-RH6R22YBF5.adec5d` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.79 J/mol (basis unstated)/K | 895 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 536; `ORC-UJHHNJ3MFD.eb1fcf` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.32 J/mol (basis unstated)/K | 895 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 538; `ORC-VL7TICIXJQ.852cfb` |  |
| Heat capacity; _printed: Cp (exp)_ | 26.81 J/mol (basis unstated)/K | 895 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 532; `ORC-YG2YV7HO2A.e6d3ec` |  |
| Heat capacity; _printed: Cp (exp)_ | 26.85 J/mol (basis unstated)/K | 900 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 541; `ORC-64JNGIEHBI.54e4bc` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.7 J/mol (basis unstated)/K | 900 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 549; `ORC-BJAUHRAKED.c72cc4` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.52 J/mol (basis unstated)/K | 900 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 548; `ORC-DTLW3AMKEY.c2656e` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.89 J/mol (basis unstated)/K | 900 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 545; `ORC-ESDI6UCY46.77a4cc` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.25 J/mol (basis unstated)/K | 900 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 547; `ORC-FOY7Q4Z43Y.322aab` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.57 J/mol (basis unstated)/K | 900 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 544; `ORC-QRGOF2LSXO.5c0345` |  |
| Heat capacity; _printed: Cp (exp)_ | 27.85 J/mol (basis unstated)/K | 900 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 542; `ORC-T2OVVDXVDH.be7e8a` |  |
| Heat capacity; _printed: Cp (exp)_ | 29.03 J/mol (basis unstated)/K | 900 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 546; `ORC-WZIQOQ2MJK.0ac30c` |  |
| Heat capacity; _printed: Cp (exp)_ | 28.21 J/mol (basis unstated)/K | 900 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996 | Table 3, p. 5, row 543; `ORC-YDRAM3X6BX.9e2db9` |  |

### Activity / EMF / Gibbs energy (36)

Table: Activity / EMF / Gibbs energy, Ga–Pb system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| Activity Pb; _printed: a(Pb)_ | 0.809 1 | 1000 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996; _cites Kwong 1973_ [doi](https://doi.org/10.1016/0022-5088%2873%2990149-5) | Table 1, p. 3, row 29; `ORC-3Z5S7VXILD.ddf57f` |  |
| Activity Pb; _printed: a(Pb)_ | 0.94 1 | 1000 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996; _cites Sommer 1978_ | Table 1, p. 3, row 34; `ORC-4IDKX2N35D.fa4850` |  |
| Activity Pb; _printed: a(Pb)_ | 0.649 1 | 1000 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996; _cites Kwong 1973_ [doi](https://doi.org/10.1016/0022-5088%2873%2990149-5) | Table 1, p. 3, row 21; `ORC-63QYRBVRYF.0f4534` |  |
| Activity Pb; _printed: a(Pb)_ | 0.224 1 | 1000 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996; _cites Kwong 1973_ [doi](https://doi.org/10.1016/0022-5088%2873%2990149-5) | Table 1, p. 3, row 1; `ORC-7ETPQ4MBKX.135069` |  |
| Activity Pb; _printed: a(Pb)_ | 0.419 1 | 1000 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996; _cites Kwong 1973_ [doi](https://doi.org/10.1016/0022-5088%2873%2990149-5) | Table 1, p. 3, row 9; `ORC-7G4J3DVKFH.bac4e8` |  |
| Activity Pb; _printed: a(Pb)_ | 0.496 1 | 1000 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996; _cites Kwong 1973_ [doi](https://doi.org/10.1016/0022-5088%2873%2990149-5) | Table 1, p. 3, row 13; `ORC-7I45ALU6KN.4a14b7` |  |
| Activity Pb; _printed: a(Pb)_ | 0.86 1 | 1000 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996; _cites Sommer 1978_ | Table 1, p. 3, row 26; `ORC-AMA3YPXTQA.3ee7e1` |  |
| Activity Pb; _printed: a(Pb)_ | 0.82 1 | 1000 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996; _cites Sommer 1978_ | Table 1, p. 3, row 22; `ORC-BC2N4FHDLQ.7412d9` |  |
| Activity Pb; _printed: a(Pb)_ | 0.904 1 | 1000 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996; _cites Kwong 1973_ [doi](https://doi.org/10.1016/0022-5088%2873%2990149-5) | Table 1, p. 3, row 33; `ORC-CRRFPLQB7C.75bbca` |  |
| Activity Pb; _printed: a(Pb)_ | 0.88 1 | 1000 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996; _cites Sommer 1978_ | Table 1, p. 3, row 30; `ORC-KHXM4SENVO.c5514c` |  |
| Activity Pb; _printed: a(Pb)_ | 0.39 1 | 1000 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996; _cites Sommer 1978_ | Table 1, p. 3, row 2; `ORC-L7ZABRV5H7.546922` |  |
| Activity Pb; _printed: a(Pb)_ | 0.726 1 | 1000 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996; _cites Kwong 1973_ [doi](https://doi.org/10.1016/0022-5088%2873%2990149-5) | Table 1, p. 3, row 25; `ORC-LJTN6HCDSM.1c619d` |  |
| Activity Pb; _printed: a(Pb)_ | 0.567 1 | 1000 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996; _cites Kwong 1973_ [doi](https://doi.org/10.1016/0022-5088%2873%2990149-5) | Table 1, p. 3, row 17; `ORC-MONU7THU37.c63d16` |  |
| Activity Pb; _printed: a(Pb)_ | 0.64 1 | 1000 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996; _cites Sommer 1978_ | Table 1, p. 3, row 10; `ORC-NCRGVLCD6P.741de7` |  |
| Activity Pb; _printed: a(Pb)_ | 0.7 1 | 1000 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996; _cites Sommer 1978_ | Table 1, p. 3, row 14; `ORC-OCJX2Y6DYH.6cd6bc` |  |
| Activity Pb; _printed: a(Pb)_ | 0.53 1 | 1000 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996; _cites Sommer 1978_ | Table 1, p. 3, row 6; `ORC-WSBJJ2R4IB.0d03de` |  |
| Activity Pb; _printed: a(Pb)_ | 0.79 1 | 1000 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996; _cites Sommer 1978_ | Table 1, p. 3, row 18; `ORC-YK6HEGEZUA.cd6cb7` |  |
| Activity Pb; _printed: a(Pb)_ | 0.324 1 | 1000 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996; _cites Kwong 1973_ [doi](https://doi.org/10.1016/0022-5088%2873%2990149-5) | Table 1, p. 3, row 5; `ORC-ZGNAFNTX2H.ba1745` |  |
| Activity Pb; _printed: a(Pb)_ | 0.6 1 | 1100 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996; _cites Kononenko 1975_ | Table 1, p. 3, row 3; `ORC-7IG4VNLC2P.b4239a` |  |
| Activity Pb; _printed: a(Pb)_ | 0.7 1 | 1100 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996; _cites Kononenko 1975_ | Table 1, p. 3, row 7; `ORC-7TTFKZHIPV.419625` |  |
| Activity Pb; _printed: a(Pb)_ | 0.83 1 | 1100 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996; _cites Kononenko 1975_ | Table 1, p. 3, row 27; `ORC-CTODGIWVL3.a17550` |  |
| Activity Pb; _printed: a(Pb)_ | 0.87 1 | 1100 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996; _cites Kononenko 1975_ | Table 1, p. 3, row 31; `ORC-NG55AIS4TJ.07a871` |  |
| Activity Pb; _printed: a(Pb)_ | 0.82 1 | 1100 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996; _cites Kononenko 1975_ | Table 1, p. 3, row 23; `ORC-O5LVXC64ZY.f87753` |  |
| Activity Pb; _printed: a(Pb)_ | 0.83 1 | 1100 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996; _cites Kononenko 1975_ | Table 1, p. 3, row 19; `ORC-SOFJS32FMR.4da669` |  |
| Activity Pb; _printed: a(Pb)_ | 0.81 1 | 1100 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996; _cites Kononenko 1975_ | Table 1, p. 3, row 15; `ORC-WKES4ICTQ4.8feb08` |  |
| Activity Pb; _printed: a(Pb)_ | 0.79 1 | 1100 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996; _cites Kononenko 1975_ | Table 1, p. 3, row 11; `ORC-YDWPXBI466.55945a` |  |
| Activity Pb; _printed: a(Pb)_ | 0.91 1 | 1100 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996; _cites Kononenko 1975_ | Table 1, p. 3, row 35; `ORC-YQQ3XDLS4L.9fd076` |  |
| Activity Pb; _printed: a(Pb)_ | 0.51 1 | 1143 | liquid; _alloy: Ga 0.9, Pb 0.1_ | experimental | [2] Mathon 1996; _cites Desideri 1973_ [doi](https://doi.org/10.1021/je60056a024) | Table 1, p. 3, row 4; `ORC-76ERFUZKRD.ddd3f2` |  |
| Activity Pb; _printed: a(Pb)_ | 0.77 1 | 1143 | liquid; _alloy: Ga 0.2, Pb 0.8_ | experimental | [2] Mathon 1996; _cites Desideri 1973_ [doi](https://doi.org/10.1021/je60056a024) | Table 1, p. 3, row 32; `ORC-7EJZDTGN6G.668235` |  |
| Activity Pb; _printed: a(Pb)_ | 0.86 1 | 1143 | liquid; _alloy: Ga 0.1, Pb 0.9_ | experimental | [2] Mathon 1996; _cites Desideri 1973_ [doi](https://doi.org/10.1021/je60056a024) | Table 1, p. 3, row 36; `ORC-7JROAITAUC.580a82` |  |
| Activity Pb; _printed: a(Pb)_ | 0.74 1 | 1143 | liquid; _alloy: Ga 0.4, Pb 0.6_ | experimental | [2] Mathon 1996; _cites Desideri 1973_ [doi](https://doi.org/10.1021/je60056a024) | Table 1, p. 3, row 24; `ORC-HTDXV6BWSA.8e2e03` |  |
| Activity Pb; _printed: a(Pb)_ | 0.64 1 | 1143 | liquid; _alloy: Ga 0.8, Pb 0.2_ | experimental | [2] Mathon 1996; _cites Desideri 1973_ [doi](https://doi.org/10.1021/je60056a024) | Table 1, p. 3, row 8; `ORC-LNWB2KWTAF.70c20c` |  |
| Activity Pb; _printed: a(Pb)_ | 0.73 1 | 1143 | liquid; _alloy: Ga 0.5, Pb 0.5_ | experimental | [2] Mathon 1996; _cites Desideri 1973_ [doi](https://doi.org/10.1021/je60056a024) | Table 1, p. 3, row 20; `ORC-QLGO7RDCW4.1852c7` |  |
| Activity Pb; _printed: a(Pb)_ | 0.72 1 | 1143 | liquid; _alloy: Ga 0.6, Pb 0.4_ | experimental | [2] Mathon 1996; _cites Desideri 1973_ [doi](https://doi.org/10.1021/je60056a024) | Table 1, p. 3, row 16; `ORC-RPTXZATS7B.382ea4` |  |
| Activity Pb; _printed: a(Pb)_ | 0.7 1 | 1143 | liquid; _alloy: Ga 0.7, Pb 0.3_ | experimental | [2] Mathon 1996; _cites Desideri 1973_ [doi](https://doi.org/10.1021/je60056a024) | Table 1, p. 3, row 12; `ORC-S5TOUNJSYJ.a58abe` |  |
| Activity Pb; _printed: a(Pb)_ | 0.75 1 | 1143 | liquid; _alloy: Ga 0.3, Pb 0.7_ | experimental | [2] Mathon 1996; _cites Desideri 1973_ [doi](https://doi.org/10.1021/je60056a024) | Table 1, p. 3, row 28; `ORC-TQL4DWRG4B.6def12` |  |

## Sources

Reporting papers the values were read from (a value cited from another work names that work in its row).

1. I Ansara, F Ajersch, The Ga-Pb (Gallium-Lead) System, JPE 12, 73-77 (1991). [doi:10.1007/bf02663678](https://doi.org/10.1007/bf02663678)
2. M. Mathon, J.M. Miane, P. Gaune, M. Gambino, J.P. Bros, Gallium + lead system: molar heat capacity and miscibility gap, Journal of Alloys and Compounds 237, 155-164 (1996). [doi:10.1016/0925-8388(95)02178-7](https://doi.org/10.1016/0925-8388%2895%2902178-7)

## Please cite

- R. Arróyave, J. Saal, D. Shin, ORCHID-Values: thermodynamic and phase-equilibrium values read from the literature (version 2026.10.1; Version 1, machine-extracted), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-literature
- R. Arróyave, J. Saal, D. Shin, ORCHID-Diagrams: calculated binary phase diagrams (version 2026.10.1), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-phase-diagrams
- R. Arróyave, J. Saal, D. Shin, ORCHID-Hulls: binary convex hulls (Materials Project, OQMD, assessed CALPHAD) (version 2026.10.1), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-hulls
- R. Arróyave, J. Saal, D. Shin, ORCHID data: umbrella record of the ORCHID datasets (version 2026.10.1; Version 1, machine-extracted), Zenodo (2026). https://doi.org/10.5281/zenodo.PENDING-orchid-data

Also cite the original source of every value you use (paper_citation / paper_doi, and cited_dois for values the paper cites from earlier work); B. Hallstedt, The SGTE collection of binary datasets, Calphad 89 (2025) 102833, https://doi.org/10.1016/j.calphad.2025.102833 (CC BY 4.0), and the original assessment named in each file; A. Jain et al., The Materials Project: A materials genome approach to accelerating materials innovation, APL Materials 1 (2013) 011002, https://doi.org/10.1063/1.4812323 (CC BY 4.0); J. E. Saal et al., JOM 65 (2013) 1501, https://doi.org/10.1007/s11837-013-0755-4 and S. Kirklin et al., npj Comput. Mater. 1 (2015) 15010, https://doi.org/10.1038/npjcompumats.2015.10 (CC BY 4.0).

Version 1, machine-extracted: values were read by language-model readers constrained to quote their source and checked automatically, and the release was then audited on the printed pages by adversarial audits, an independent second review of fit-facing records and a preliminary human review of a frozen sample. Flags such as accepted and ESPEI-ready record screening results, not certification; known issues are listed in the release notes.

```bibtex
@misc{orchid_literature_2026,
  author    = {Arr{\'o}yave, Raymundo and Saal, James and Shin, Dongwon},
  title     = {{ORCHID-Values: thermodynamic and phase-equilibrium values read from the literature}},
  version   = {2026.10.1},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.PENDING-literature},
  url       = {https://doi.org/10.5281/zenodo.PENDING-literature},
  note      = {Version 1, machine-extracted}
}

@misc{orchid_phase_diagrams_2026,
  author    = {Arr{\'o}yave, Raymundo and Saal, James and Shin, Dongwon},
  title     = {{ORCHID-Diagrams: calculated binary phase diagrams}},
  version   = {2026.10.1},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.PENDING-phase-diagrams},
  url       = {https://doi.org/10.5281/zenodo.PENDING-phase-diagrams}
}

@misc{orchid_hulls_2026,
  author    = {Arr{\'o}yave, Raymundo and Saal, James and Shin, Dongwon},
  title     = {{ORCHID-Hulls: binary convex hulls (Materials Project, OQMD, assessed CALPHAD)}},
  version   = {2026.10.1},
  publisher = {Zenodo},
  year      = {2026},
  doi       = {10.5281/zenodo.PENDING-hulls},
  url       = {https://doi.org/10.5281/zenodo.PENDING-hulls}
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

Derived data CC BY 4.0 ([licence](https://creativecommons.org/licenses/by/4.0/)): cite ORCHID ([CITATION.cff](https://data.orchid-project.org/CITATION.cff)) and the original sources. Quotes are short excerpts kept so that each value can be checked; they remain under the publishers' copyright and are not relicensed. Source papers, page images and full text are not redistributed. Field reference: [SCHEMA.md](https://data.orchid-project.org/literature/SCHEMA.md). Machine-readable guide: [llms.txt](https://data.orchid-project.org/llms.txt). Found an error? The report link of a value (Markdown: its id, ORC-..., in the Location column) opens a pre-filled GitHub issue, https://github.com/orchid-calphad/orchid-data/issues/new?template=report-value-error.yml&record_id=\<id>, carrying only the record id, source and value; [how to contribute](https://orchid-project.org/contribute/).
