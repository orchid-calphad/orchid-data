# NaCl-KCl (v0.1): origin and calculation domain

This note describes `NaCl-KCl.dat` in this folder (SHA-256 `cb78e607c76c3ca2a45c58232d9afc3bfa86a99ab94488e746de4aaf2eeb2a21`), checked against the file itself. The note shipped with Hephaestus v0.8.1 is kept unchanged beside it as `PROVENANCE_v0.8.1.md`. Where the two differ, this note and the file govern.

The file is from Hephaestus v0.8.1 (doi:10.5281/zenodo.24353451). It is byte-identical to the file in Hephaestus v0.7.0 (doi:10.5281/zenodo.24210541).

## Phases and sources

Phase names are given as they appear in the file.

| phase | model | end members | parameters | data |
|---|---|---|---|---|
| `NACL-KCL-LIQUID` | MQMQA (SUBQ), one anion | TKV evaluation via the Chlorides reference<br>C<sub>p</sub> from Maier-Kelley fits to Barin points | fitted here: one term | Hersh and Kleppa 1965 mixing enthalpy |
| `HALITE` | CEF | TKV evaluation via the Chlorides reference<br>C<sub>p</sub> from Maier-Kelley fits to Barin points | W set from the evaluated 768.15 K consolute point (Sangster and Pelton 1987) | - |

The liquid uses the modified quasichemical model in the quadruplet approximation (MQMQA) of Pelton et al. (2000) and Pelton and Chartrand (2001), doi:10.1007/s11663-000-0103-2 and doi:10.1007/s11661-001-0226-3.

## Calculation domain

- **Fitted data.** One liquid mixing enthalpy at x = 0.5 and 1083 K (Hersh and Kleppa 1965). The evaluated solvus consolute point at 768.15 K (Sangster and Pelton 1987).
- **Recommended temperature range.** 298.15-1150 K. This is our judgment from the data and end-member ranges above, not a fitted limit.
- **Composition.** Full binary. The liquidus minimum is a prediction, 913.6 K compared with 931.15 K measured.
- **End members.** TKV evaluation. Solid heat capacities are Maier-Kelley fits to Barin points over 298-1000 K.
- **Pressure.** 1 bar (0.1 MPa) standard state, as in the Robie and Hemingway, JANAF and CODATA tables the end members come from. No volume terms, so the energies do not depend on pressure. The fitted measurements were made at 1 atm.
- **Gas.** No gas phase. Vaporization of the chlorides is not modeled.
- **Above 6000 K.** Every end-member function in the file ends its last interval at 6000 K. That limit belongs to the file format and says nothing about validity. Above it the codes differ. Hephaestus v0.8.1 carries the last range on and logs the use. In pycalphad 0.11.2 the liquid end members fall to zero while the stoichiometric solids carry on (checked on Al2O3-SiO2.dat at 6100 K). No calculation with this database is meaningful anywhere near 6000 K.
- **Below 298.15 K.** The end-member data begin at 298.15 K. The .dat gives no lower limit, so the uTDB writes 0.01 K, which only marks a limit the source did not give.

## Known limits

- The liquidus shape is not fitted. The minimum comes out 17.6 K low (Sangster and Pelton 1987, validation only).

## Where the v0.8.1 note differs from the file

- The .dat header calls the file an oxide-slag database. It is a chloride salt database.

License CC BY-SA 4.0, Odinzen LLC.
