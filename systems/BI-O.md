# Bi–O system

> Bi–O system: 81 accepted literature values (model expression 38, invariant reaction 21, formation 11, heat capacity / entropy / enthalpy 6) and 1 calculated phase diagram(s) from ORCHID, each value with evidence class, source, page and quote.

HTML: https://data.orchid-project.org/systems/BI-O.html · Markdown: https://data.orchid-project.org/systems/BI-O.md

81 accepted literature values from 1 paper(s) (experimental 74, model 6, unspecified 1); 1 calculated phase diagram(s). 5 further extracted value(s) not accepted by the reader-agreement checks are only in the JSON/CSV.

Data: [JSON](https://data.orchid-project.org/literature/systems/BI-O.json) · [CSV](https://data.orchid-project.org/systems/BI-O.csv) · [interactive explorer](https://orchid-project.org/data-explorer/#BI-O) · [interactive phase diagram](https://orchid-project.org/phase-diagrams/#BI-O/BiO-95Ris-LB.json) · [phases (6)](https://data.orchid-project.org/phases/pages/BI-O.html) · [papers (bibliography)](https://data.orchid-project.org/bibliography/pages/systems/BI-O.html) · [Markdown](https://data.orchid-project.org/systems/BI-O.md)

Table: Accepted values by evidence class

| Evidence class | Values |
|---|---:|
| experimental | 74 |
| model | 6 |
| unspecified | 1 |

Table: Accepted values by property group

| Property group | Values |
|---|---:|
| invariant reaction | 21 |
| phase transition | 5 |
| formation | 11 |
| heat capacity / entropy / enthalpy | 6 |
| model expression | 38 |

## Calculated phase diagrams

Binary phase diagrams calculated with pycalphad 0.11.2 from the SGTE binary collection (Hallstedt 2025, CC BY 4.0). Evidence class: model.

Table: Assessments with a calculated phase diagram

| TDB file | Assessment | SHA-256 | Links |
|---|---|---|---|
| BiO-95Ris-LB.tdb | D. Risold, B. Hallstedt, L.J. Gauckler, H.L. Lukas, S.G. Fries, J. Phase Equilib., 16, 223-34(1995). [doi:10.1007/BF02667306](https://doi.org/10.1007/BF02667306) | `77661bfd1c983207a3cf6a8d0a28007fb87424f1838742298c5fd6ec93295bfa` | [viewer](https://orchid-project.org/phase-diagrams/#BI-O/BiO-95Ris-LB.json) · [TDB](https://orchid-project.org/data/databases/sgte-binary/BiO-95Ris-LB.tdb) · [JSON](https://data.orchid-project.org/phase-diagrams/sgte/BiO-95Ris-LB.json) |

Table: Calculated three-phase invariants (model, mole fraction of the second component)

| TDB file | T (K) | Phases at the invariant |
|---|---:|---|
| BiO-95Ris-LB.tdb | 1060.59 | ION#2 (x(O) 0.0053) + ION (x(O) 0.5921) + BI2O3_C1 (x(O) 0.6) |
| BiO-95Ris-LB.tdb | 1002.13 | ION (x(O) 0.00307) + BI2O3_ALPHA (x(O) 0.6) + BI2O3_C1 (x(O) 0.6) |
| BiO-95Ris-LB.tdb | 544.55 | RHOMBOHEDRAL_A7 (x(O) 0) + ION (x(O) 0) + BI2O3_ALPHA (x(O) 0.6) |

Convex hulls: [Materials Project DFT hull](https://data.orchid-project.org/hulls/dft-mp/BI/BI-O.json) · [OQMD DFT hull](https://data.orchid-project.org/hulls/dft-oqmd/BI/BI-O.json)

## Invariant reactions (literature)

Table: Invariant reactions reported in the literature for the Bi–O system (21)

| T (K) | Reaction / phases | Compositions (mole fraction) | Class | Source | Location | Quote |
|---:|---|---|---|---|---|---|
| 1095 | monotectic: L2 -> L1 + δ-Bi2O3 (monotectic) | δ-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Mehrotra 1976_ | Table I, p. 3, row 7; `ORC-DSX57YEBWQ` |  |
| 1093 | monotectic: L2 -> L1 + δ-Bi2O3 (monotectic) | δ-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Rao 1975_ | Table I, p. 3, row 6; `ORC-UJA7IMUOB6` |  |
| 1090 | monotectic: L2 -> L1 + δ-Bi2O3 (monotectic) | δ-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites B 1979_ | Table I, p. 3, row 8; `ORC-KGCTCR6RGE` |  |
| 1077 | monotectic: L2 -> L1 + δ-Bi2O3 (monotectic) | δ-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites S 1984_ | Table I, p. 3, row 9; `ORC-63W34HWRH6` |  |
| 1061 | monotectic: L2 -> L1 + δ-Bi2O3 (monotectic) | L2: O 0.592; L1: O 0.005; δ-Bi2O3: O 0.6 | model | [1] Risold 1995 | Table I, p. 3, row 10; `ORC-2VST2NGYYX` |  |
| 1003 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites ref. 79Har_ | Table I, p. 3, row 16; `ORC-6ZHSX4ICN3` |  |
| 1003 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Levin 1965_ [doi](https://doi.org/10.6028/jres.069a.023) | Table I, p. 3, row 12; `ORC-FXMHWXKO3I` |  |
| 1003 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Korobeinikova 1976_ | Table I, p. 3, row 15; `ORC-JXB7BQPI6N` |  |
| 1003 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Cubicciotti 1967_ [doi](https://doi.org/10.1021/je60035a021) | Table I, p. 3, row 13; `ORC-OXXZSCD65D` |  |
| 1002 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites ref. 79Har_ | Table I, p. 3, row 17; `ORC-DIOLO6HKL3` |  |
| 1002 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6; L1: O 0.003 | model | [1] Risold 1995 | Table I, p. 3, row 25; `ORC-VKBX4GYFZ3` |  |
| 1000 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Rao 1969_ [doi](https://doi.org/10.1021/j100723a031) | Table I, p. 3, row 14; `ORC-O5R7NLDJGM` |  |
| 997 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Kameda 1991_ [doi](https://doi.org/10.2320/jinstmet1952.55.5_536) | Table I, p. 3, row 23; `ORC-AQFEHFCL7K` |  |
| 997 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Kameda 1992_ [doi](https://doi.org/10.2320/jinstmet1952.56.8_900) | Table I, p. 3, row 24; `ORC-NP7DG4REST` |  |
| 997 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Fitzner 1980_ [doi](https://doi.org/10.1016/0040-6031%2880%2987127-9) | Table I, p. 3, row 21; `ORC-S6F72H7KE4` |  |
| 991 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Mehrotra 1976_ | Table I, p. 3, row 19; `ORC-2FIBYKG43Y` |  |
| 990 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Gattow 1962_ [doi](https://doi.org/10.1002/zaac.19623180307) | Table I, p. 3, row 11; `ORC-FDIQLMVNY2` |  |
| 980 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites B 1979_ | Table I, p. 3, row 20; `ORC-YYCSHKPZFM` |  |
| 978 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Rao 1971_ [doi](https://doi.org/10.1016/0036-9748%2871%2990168-2) | Table I, p. 3, row 18; `ORC-4WOXUFKWXY` |  |
| 974 | polymorphic: δ-Bi2O3 -> α-Bi2O3 (+ L1) (solid state transition) | δ-Bi2O3: O 0.6; α-Bi2O3: O 0.6 | experimental | [1] Risold 1995; _cites Schaefer 1985_ | Table I, p. 3, row 22; `ORC-JRE7NW4VTZ` |  |
| 544 | eutectic: L1 -> Bi + α-Bi2O3 (eutectic) | L1: O 4.000e-7; Bi: O 0; α-Bi2O3: O 0.6 | model | [1] Risold 1995 | Table I, p. 3, row 26; `ORC-5JXFUIJ5SC` |  |

## Formation enthalpies

Literature values in kJ/mol-atom where the per-atom basis is known. DFT columns: the lowest-energy entry at the same composition (Materials Project 2026.04.13, OQMD v1.8; different energy references, never averaged), from [dft_parity.json](https://data.orchid-project.org/literature/dft_parity.json).

Table: Enthalpies of formation, Bi–O system (11)

| Phase | Compound | Value | T (K) | Class | MP DFT (kJ/mol-atom) | OQMD DFT (kJ/mol-atom) | Source | Location | Quote |
|---|---|---:|---:|---|---:|---:|---|---|---|
| α-Bi2O3 |  | -590.2 kJ/mol (basis unstated) | 298.15 | experimental |  |  | [1] Risold 1995; _cites S 1984_ | Table 6, p. 5, row 8; `ORC-OV4327JKMU.0511c4` |  |
| α-Bi2O3 |  | -587.5 kJ/mol (basis unstated) | 298.15 | experimental |  |  | [1] Risold 1995; _cites Sidorov 1980_ | Table 6, p. 5, row 4; `ORC-J4DSL4K7B4.c57f07` |  |
| α-Bi2O3 |  | -581.6 kJ/mol (basis unstated) | 298.15 | experimental |  |  | [1] Risold 1995; _cites Cahen 1978_ | Table 6, p. 5, row 7; `ORC-OJPGWWQJFA.156ad1` |  |
| α-Bi2O3 |  | -576.6 kJ/mol (basis unstated) | 298.15 | experimental |  |  | [1] Risold 1995; _cites Ditte 1892_ | Table 6, p. 5, row 1; `ORC-QJHRT2DSD5.6a1c89` |  |
| α-Bi2O3 |  | -573.9 kJ/mol (basis unstated) | 298.15 | experimental |  |  | [1] Risold 1995; _cites Mah 1961_ | Table 6, p. 5, row 3; `ORC-4L54DAXTZQ.fd2434` |  |
| α-Bi2O3 |  | -570.3 kJ/mol (basis unstated) | 298.15 | unspecified |  |  | [1] Risold 1995 | Table 6, p. 5, row 11; `ORC-CE2AYHS5CG.21aeec` |  |
| α-Bi2O3 |  | -569 kJ/mol (basis unstated) | 298.15 | experimental |  |  | [1] Risold 1995; _cites Mixter 1909_ [doi](https://doi.org/10.2475/ajs.s4-28.164.103) | Table 6, p. 5, row 2; `ORC-FE5P6TD3EI.6e8b84` |  |
| α-Bi2O3 |  | -567.8 kJ/mol (basis unstated) | 298.15 | experimental |  |  | [1] Risold 1995; _cites Schaefer 1985_ | Table 6, p. 5, row 10; `ORC-HPLILAXRNR.4eed50` |  |
| α-Bi2O3 |  | -567.4 kJ/mol (basis unstated) | 298.15 | experimental |  |  | [1] Risold 1995; _cites Rao 1971_ [doi](https://doi.org/10.1016/0036-9748%2871%2990168-2) | Table 6, p. 5, row 5; `ORC-VK6YYTBX2Y.10a852` |  |
| α-Bi2O3 |  | -563.4 kJ/mol (basis unstated) | 298.15 | experimental |  |  | [1] Risold 1995; _cites S 1984_ | Table 6, p. 5, row 9; `ORC-QJKRW7LKDA.b090d9` |  |
| α-Bi2O3 |  | -550.6 kJ/mol (basis unstated) | 298.15 | experimental |  |  | [1] Risold 1995; _cites Chatterji 1973_ [doi](https://doi.org/10.1149/1.2403593) | Table 6, p. 5, row 6; `ORC-YP5NCGRC3Y.2eb4ba` |  |

## Other properties

### Phase transition (5)

Table: Phase transition, Bi–O system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| Phase transition | 1097 K | 1097 | congruent melting: L2 -> δ-Bi2O3 (melting point of Bi2O3); _L2: O 0.6; δ-Bi2O3: O 0.6_ | experimental | [1] Risold 1995; _cites ref. 79Har_ | Table I, p. 3, row 4; `ORC-26UXG4RH2M` |  |
| Phase transition | 1097 K | 1097 | congruent melting: L2 -> δ-Bi2O3 (melting point of Bi2O3); _L2: O 0.6; δ-Bi2O3: O 0.6_ | experimental | [1] Risold 1995; _cites Gattow 1964_ [doi](https://doi.org/10.1002/zaac.19643280106) | Table I, p. 3, row 1; `ORC-7OYXK6X5FM` |  |
| Phase transition | 1098 K | 1098 | congruent melting: L2 -> δ-Bi2O3 (melting point of Bi2O3); _L2: O 0.6; δ-Bi2O3: O 0.6_ | experimental | [1] Risold 1995; _cites Levin 1965_ [doi](https://doi.org/10.6028/jres.069a.023) | Table I, p. 3, row 2; `ORC-CI2KUOR57N` |  |
| Phase transition | 1098 K | 1098 | congruent melting: L2 -> δ-Bi2O3 (melting point of Bi2O3); _L2: O 0.6; δ-Bi2O3: O 0.6_ | model | [1] Risold 1995 | Table I, p. 3, row 5; `ORC-YCR2QBEFCJ` |  |
| Phase transition | 1101 K | 1101 | congruent melting: L2 -> δ-Bi2O3 (melting point of Bi2O3); _L2: O 0.6; δ-Bi2O3: O 0.6_ | experimental | [1] Risold 1995; _cites Cubicciotti 1967_ [doi](https://doi.org/10.1021/je60035a021) | Table I, p. 3, row 3; `ORC-ANZLVWHAYC` |  |

### Heat capacity / entropy / enthalpy (6)

Table: Heat capacity / entropy / enthalpy, Bi–O system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| Entropy; _printed: S298_ | 30 J/mol-atom/K | 298.15 | α-Bi2O3; _alloy: O 0.6_ | experimental | [1] Risold 1995; _cites ref. 81Gor_ | Table 3, p. 4, row 2; `ORC-3VILAPVISA.3f57c5` |  |
| Entropy; _printed: S298_ | 30.2 J/mol-atom/K | 298.15 | α-Bi2O3; _alloy: O 0.6_ | experimental | [1] Risold 1995; _cites C 1937_ | Table 3, p. 4, row 1; `ORC-6RIV3B2RHZ.2feb44` |  |
| Entropy; _printed: S298_ | 29.7 J/mol-atom/K | 298.15 | α-Bi2O3; _alloy: O 0.6_ | model | [1] Risold 1995 | Table 3, p. 4, row 3; `ORC-GBGJCANV7O.509ce2` |  |
| Heat capacity; _printed: Cp_ | 22.68 J/mol-atom/K | 298.15 | α-Bi2O3; _alloy: O 0.6_ | experimental | [1] Risold 1995; _cites ref. 81Gor_ | Table 3, p. 4, row 2; `ORC-3VILAPVISA.180b5e` |  |
| Heat capacity; _printed: Cp_ | 22.4 J/mol-atom/K | 298.15 | α-Bi2O3; _alloy: O 0.6_ | experimental | [1] Risold 1995; _cites C 1937_ | Table 3, p. 4, row 1; `ORC-6RIV3B2RHZ.2c2e14` |  |
| Heat capacity; _printed: Cp_ | 22.42 J/mol-atom/K | 298.15 | α-Bi2O3; _alloy: O 0.6_ | model | [1] Risold 1995 | Table 3, p. 4, row 3; `ORC-GBGJCANV7O.8b948c` |  |

### Model expression (38)

Table: Model expression, Bi–O system

| Property | Value | T (K) | Phases / composition | Class | Source | Location | Quote |
|---|---:|---:|---|---|---|---|---|
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 252.8 J/mol/K |  | L | experimental | [1] Risold 1995; _cites Rao 1975_ | Table 7, p. 6, row 27; `ORC-2VZQKMLSBD.d661c8` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -545681 J/mol |  | L | experimental | [1] Risold 1995; _cites Rao 1975_ | Table 7, p. 6, row 27; `ORC-2VZQKMLSBD.e10855` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 229.7 J/mol/K |  | L | experimental | [1] Risold 1995; _cites B 1979_ | Table 7, p. 6, row 36; `ORC-7W5IMD7QPQ.31b6dc` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -518007 J/mol |  | L | experimental | [1] Risold 1995; _cites B 1979_ | Table 7, p. 6, row 36; `ORC-7W5IMD7QPQ.ed2d46` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 156.9 J/mol/K |  | L | experimental | [1] Risold 1995; _cites Codron 1972_ | Table 7, p. 6, row 25; `ORC-G6ICYWYGCV.26b312` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -373422 J/mol |  | L | experimental | [1] Risold 1995; _cites Codron 1972_ | Table 7, p. 6, row 25; `ORC-G6ICYWYGCV.dd1098` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -498900 J/mol |  | L | experimental | [1] Risold 1995; _cites Mehrotra 1976_ | Table 7, p. 6, row 31; `ORC-QS4LIB6EG3.1a1835` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 217.8 J/mol/K |  | L | experimental | [1] Risold 1995; _cites Mehrotra 1976_ | Table 7, p. 6, row 31; `ORC-QS4LIB6EG3.8d6681` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -415471 J/mol |  | L | experimental | [1] Risold 1995; _cites ref. 79Hah_ | Table 7, p. 6, row 33; `ORC-SDPFIRETGQ.9b88e3` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 129.7 J/mol/K |  | L | experimental | [1] Risold 1995; _cites ref. 79Hah_ | Table 7, p. 6, row 33; `ORC-SDPFIRETGQ.c5a581` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 235.91 J/mol/K |  | L | experimental | [1] Risold 1995; _cites S 1984_ | Table 7, p. 6, row 40; `ORC-TMLXGNUTB4.09c856` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -520840 J/mol |  | L | experimental | [1] Risold 1995; _cites S 1984_ | Table 7, p. 6, row 40; `ORC-TMLXGNUTB4.56d31e` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -581994 J/mol |  | α | experimental | [1] Risold 1995; _cites Schaefer 1985_ | Table 7, p. 6, row 41; `ORC-AH4NPAD27G.f73ff8` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 314.42 J/mol/K |  | α | experimental | [1] Risold 1995; _cites Fitzner 1980_ [doi](https://doi.org/10.1016/0040-6031%2880%2987127-9) | Table 7, p. 6, row 37; `ORC-I2NNSRGPNM.aa13ee` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 334.5 J/mol/K |  | α | experimental | [1] Risold 1995; _cites Rao 1971_ [doi](https://doi.org/10.1016/0036-9748%2871%2990168-2) | Table 7, p. 6, row 24; `ORC-I74BM6XNOH.16bcf5` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -629608 J/mol |  | α | experimental | [1] Risold 1995; _cites Rao 1971_ [doi](https://doi.org/10.1016/0036-9748%2871%2990168-2) | Table 7, p. 6, row 24; `ORC-I74BM6XNOH.9dd530` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 293.9 J/mol/K |  | α | experimental | [1] Risold 1995; _cites B 1979_ | Table 7, p. 6, row 34; `ORC-J6DAPAOKFT.80b01a` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -583592 J/mol |  | α | experimental | [1] Risold 1995; _cites B 1979_ | Table 7, p. 6, row 34; `ORC-J6DAPAOKFT.beda79` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 293.4 J/mol/K |  | α | experimental | [1] Risold 1995; _cites Kameda 1992_ [doi](https://doi.org/10.2320/jinstmet1952.56.8_900) | Table 7, p. 6, row 45; `ORC-P23CINFJCG.275594` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -582520 J/mol |  | α | experimental | [1] Risold 1995; _cites Kameda 1991_ [doi](https://doi.org/10.2320/jinstmet1952.55.5_536) | Table 7, p. 6, row 43; `ORC-T2RSQONAR3.e4a741` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 315.2 J/mol/K |  | α | experimental | [1] Risold 1995; _cites Mehrotra 1976_ | Table 7, p. 6, row 29; `ORC-VS62ODW5P2.46e4c2` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -600990 J/mol |  | α | experimental | [1] Risold 1995; _cites Mehrotra 1976_ | Table 7, p. 6, row 29; `ORC-VS62ODW5P2.ec6b53` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 265.4 J/mol/K |  | α, δ | experimental | [1] Risold 1995; _cites Chatterji 1973_ [doi](https://doi.org/10.1149/1.2403593) | Table 7, p. 6, row 28; `ORC-LFZO24G2SV.bbe330` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -560196 J/mol |  | α, δ | experimental | [1] Risold 1995; _cites Chatterji 1973_ [doi](https://doi.org/10.1149/1.2403593) | Table 7, p. 6, row 28; `ORC-LFZO24G2SV.da23d0` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 267.8 J/mol/K |  | δ | experimental | [1] Risold 1995; _cites Cahen 1978_ | Table 7, p. 6, row 32; `ORC-6ZCCQMWUOC.496db8` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 253.72 J/mol/K |  | δ | experimental | [1] Risold 1995; _cites S 1984_ | Table 7, p. 6, row 39; `ORC-B3XWP7U7MQ.e337b2` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 241.8 J/mol/K |  | δ | experimental | [1] Risold 1995; _cites Schaefer 1985_ | Table 7, p. 6, row 42; `ORC-CP3I7XGNZ5.12d5a4` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -532247 J/mol |  | δ | experimental | [1] Risold 1995; _cites Schaefer 1985_ | Table 7, p. 6, row 42; `ORC-CP3I7XGNZ5.9d565a` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 271.5 J/mol/K |  | δ | experimental | [1] Risold 1995; _cites Mehrotra 1976_ | Table 7, p. 6, row 30; `ORC-IYICLSW2DC.f5935a` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 270.3 J/mol/K |  | δ | experimental | [1] Risold 1995; _cites Fitzner 1980_ [doi](https://doi.org/10.1016/0040-6031%2880%2987127-9) | Table 7, p. 6, row 38; `ORC-ML47PTVIWR.923595` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -549700 J/mol |  | δ | experimental | [1] Risold 1995; _cites Kameda 1991_ [doi](https://doi.org/10.2320/jinstmet1952.55.5_536) | Table 7, p. 6, row 44; `ORC-N7R7MKMIHG.0cfea0` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 261.06 J/mol/K |  | δ | experimental | [1] Risold 1995; _cites Kameda 1991_ [doi](https://doi.org/10.2320/jinstmet1952.55.5_536) | Table 7, p. 6, row 44; `ORC-N7R7MKMIHG.b25ce4` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 261.1 J/mol/K |  | δ | experimental | [1] Risold 1995; _cites Kameda 1992_ [doi](https://doi.org/10.2320/jinstmet1952.56.8_900) | Table 7, p. 6, row 46; `ORC-NC6GYYLYAU.467e33` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -549700 J/mol |  | δ | experimental | [1] Risold 1995; _cites Kameda 1992_ [doi](https://doi.org/10.2320/jinstmet1952.56.8_900) | Table 7, p. 6, row 46; `ORC-NC6GYYLYAU.a39bf6` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -543905 J/mol |  | δ | experimental | [1] Risold 1995; _cites B 1979_ | Table 7, p. 6, row 35; `ORC-QYBSE5JFME.6e05d5` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 253.4 J/mol/K |  | δ | experimental | [1] Risold 1995; _cites B 1979_ | Table 7, p. 6, row 35; `ORC-QYBSE5JFME.9da213` |  |
| gibbs energy expression term; _printed: ΔG (A)_ | -572613 J/mol |  | δ | experimental | [1] Risold 1995; _cites Rao 1975_ | Table 7, p. 6, row 26; `ORC-VL6R7UDXCY.83d819` |  |
| gibbs energy expression term; _printed: ΔG (B, coefficient of T)_ | 227.3 J/mol/K |  | δ | experimental | [1] Risold 1995; _cites Rao 1975_ | Table 7, p. 6, row 26; `ORC-VL6R7UDXCY.e85e9b` |  |

## Sources

Reporting papers the values were read from (a value cited from another work names that work in its row).

1. D. Risold, B. Hallstedt, L. J. Gauckler, H. L. Lukas, S. G. Fries, The bismuth-oxygen system, JPE 16 (1995). [doi:10.1007/bf02667306](https://doi.org/10.1007/bf02667306)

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
