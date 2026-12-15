# LiCl-KCl (v0.1): origin and calculation domain

This note describes `LiCl-KCl.dat` in this folder (SHA-256 `f6456baa617c267d2e196932fc3583436940f874cbc7671ac80fca626501fae8`), checked against the file itself. The note shipped with Hephaestus v0.8.1 is kept unchanged beside it as `PROVENANCE_v0.8.1.md`. Where the two differ, this note and the file govern.

The file is from Hephaestus v0.8.1 (doi:10.5281/zenodo.24353451). It is byte-identical to the file in Hephaestus v0.7.0 (doi:10.5281/zenodo.24210541).

## Phases and sources

Phase names are given as they appear in the file.

| phase | model | end members | parameters | data |
|---|---|---|---|---|
| `LICL-KCL-LIQUID` | MQMQA (SUBQ), one anion | TKV evaluation via the Chlorides reference<br>C<sub>p</sub> from Maier-Kelley fits to Barin points | fitted here: one a + bT term and one chi term | eutectic as given by Janz 1992 and Solomons 1958<br>fusion enthalpy Solomons 1958 |
| `LICL_SOLID` | stoichiometric | TKV evaluation via the Chlorides reference<br>C<sub>p</sub> from Maier-Kelley fits to Barin points | none | - |
| `KCL_SOLID` | stoichiometric | TKV evaluation via the Chlorides reference<br>C<sub>p</sub> from Maier-Kelley fits to Barin points | none | - |

The liquid uses the modified quasichemical model in the quadruplet approximation (MQMQA) of Pelton et al. (2000) and Pelton and Chartrand (2001), doi:10.1007/s11663-000-0103-2 and doi:10.1007/s11661-001-0226-3.

## Calculation domain

- **Fitted data.** The eutectic only, 626.15 K at x(LiCl) = 0.585 (Janz 1992, Solomons 1958), and its fusion enthalpy (Solomons 1958). The end members melt at 883 K (LiCl) and 1044 K (KCl).
- **Recommended temperature range.** 298.15-1100 K. This is our judgment from the data and end-member ranges above, not a fitted limit.
- **Composition.** Full binary. The liquidus shape between the eutectic and the end-member melting points is a prediction, not fitted to liquidus data. Solid solubility is neglected.
- **End members.** TKV evaluation. Solid heat capacities are Maier-Kelley fits to Barin points over 298-800 K (LiCl) and 298-1000 K (KCl). The liquid carries the solid form, so it grows cruder far above the liquidus.
- **Pressure.** 1 bar (0.1 MPa) standard state, as in the Robie and Hemingway, JANAF and CODATA tables the end members come from. No volume terms, so the energies do not depend on pressure. The fitted measurements were made at 1 atm.
- **Gas.** No gas phase. Vaporization of the chlorides is not modeled.
- **Above 6000 K.** Every end-member function in the file ends its last interval at 6000 K. That limit belongs to the file format and says nothing about validity. Above it the codes differ. Hephaestus v0.8.1 carries the last range on and logs the use. In pycalphad 0.11.2 the liquid end members fall to zero while the stoichiometric solids carry on (checked on Al2O3-SiO2.dat at 6100 K). No calculation with this database is meaningful anywhere near 6000 K.
- **Below 298.15 K.** The end-member data begin at 298.15 K. The .dat gives no lower limit, so the uTDB writes 0.01 K, which only marks a limit the source did not give.

## Known limits

- The liquidus shape is not fitted.

## Where the v0.8.1 note differs from the file

- The .dat header calls the file an oxide-slag database. It is a chloride salt database.

License CC BY-SA 4.0, Odinzen LLC.
