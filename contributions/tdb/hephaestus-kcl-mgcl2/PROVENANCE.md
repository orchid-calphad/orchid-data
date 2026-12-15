# KCl-MgCl<sub>2</sub> (v0.1): origin and calculation domain

This note describes `KCl-MgCl2.dat` in this folder (SHA-256 `3231ec96e8cdadea419b1b7ab9488a911bea23317e467106b58cb2144695e7a7`), checked against the file itself. The note shipped with Hephaestus v0.8.1 is kept unchanged beside it as `PROVENANCE_v0.8.1.md`. Where the two differ, this note and the file govern.

The file is from Hephaestus v0.8.1 (doi:10.5281/zenodo.24353451). It is byte-identical to the file in Hephaestus v0.7.0 (doi:10.5281/zenodo.24210541).

## Phases and sources

Phase names are given as they appear in the file.

| phase | model | end members | parameters | data |
|---|---|---|---|---|
| `KCL-MGCL2-LIQUID` | MQMQA (SUBQ), one anion | TKV evaluation via the Chlorides reference<br>C<sub>p</sub> from Maier-Kelley fits to Barin points<br>MgCl<sub>2</sub> C<sub>p</sub> Robie and Hemingway | fitted here with KMgCl<sub>3</sub>: one constant and one chi term | Perry and Fletcher 1993<br>Xu 2018 |
| `KCL_SOLID` | stoichiometric | TKV evaluation via the Chlorides reference<br>C<sub>p</sub> from Maier-Kelley fits to Barin points | none | - |
| `MGCL2_SOLID` | stoichiometric | TKV evaluation<br>C<sub>p</sub> the Robie and Hemingway Maier-Kelley model | none | - |
| `KMGCL3` | stoichiometric | from KCl and MgCl<sub>2</sub> | Δ<sub>f</sub>H and ΔS relative to KCl and MgCl<sub>2</sub>, fitted here with the liquid | - |

The liquid uses the modified quasichemical model in the quadruplet approximation (MQMQA) of Pelton et al. (2000) and Pelton and Chartrand (2001), doi:10.1007/s11663-000-0103-2 and doi:10.1007/s11661-001-0226-3.

## Calculation domain

- **Fitted data.** KMgCl<sub>3</sub> congruent melting at 761.65 K (Perry and Fletcher 1993). The KCl-side eutectic at 697.55 K, x(MgCl<sub>2</sub>) = 0.375, and its fusion enthalpy (Xu 2018).
- **Recommended temperature range.** 298.15-1100 K. This is our judgment from the data and end-member ranges above, not a fitted limit.
- **Composition.** Full binary. The MgCl<sub>2</sub>-side eutectic is not fitted and lies approximately 17 K from published diagrams. K<sub>2</sub>MgCl<sub>4</sub> and K<sub>3</sub>Mg<sub>2</sub>Cl<sub>7</sub> are not included.
- **End members.** TKV evaluation. KCl heat capacity fitted to Barin points over 298-1000 K. MgCl<sub>2</sub> heat capacity from the Robie and Hemingway Maier-Kelley model, 298-987 K.
- **Pressure.** 1 bar (0.1 MPa) standard state, as in the Robie and Hemingway, JANAF and CODATA tables the end members come from. No volume terms, so the energies do not depend on pressure. The fitted measurements were made at 1 atm.
- **Gas.** No gas phase. Vaporization of the chlorides is not modeled.
- **Above 6000 K.** Every end-member function in the file ends its last interval at 6000 K. That limit belongs to the file format and says nothing about validity. Above it the codes differ. Hephaestus v0.8.1 carries the last range on and logs the use. In pycalphad 0.11.2 the liquid end members fall to zero while the stoichiometric solids carry on (checked on Al2O3-SiO2.dat at 6100 K). No calculation with this database is meaningful anywhere near 6000 K.
- **Below 298.15 K.** The end-member data begin at 298.15 K. The .dat gives no lower limit, so the uTDB writes 0.01 K, which only marks a limit the source did not give.

## Known limits

- K<sub>2</sub>MgCl<sub>4</sub> and K<sub>3</sub>Mg<sub>2</sub>Cl<sub>7</sub> are not resolved.
- The Mg-side eutectic is approximately 17 K off (not fitted).

## Where the v0.8.1 note differs from the file

- We found no disagreement.

License CC BY-SA 4.0, Odinzen LLC.
