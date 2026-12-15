# NaCl-KCl-MgCl<sub>2</sub> (v0.3): origin and calculation domain

This note describes `NaCl-KCl-MgCl2.dat` in this folder (SHA-256 `498f8ba2cb15927b29f3b75d7b61df30fbeeaec78dd5957572b7e3e3f133bc5a`), checked against the file itself. The note shipped with Hephaestus v0.8.1 is kept unchanged beside it as `PROVENANCE_v0.8.1.md`. Where the two differ, this note and the file govern.

The file is from Hephaestus v0.8.1 (doi:10.5281/zenodo.24353451). It is byte-identical to the file in Hephaestus v0.7.0 (doi:10.5281/zenodo.24210541).

## Phases and sources

Phase names are given as they appear in the file.

| phase | model | end members | parameters | data |
|---|---|---|---|---|
| `NACL-KCL-MGCL2-LIQUID` | MQMQA (SUBQ), one anion | as in the three binaries | the three binaries combined (Muggianu), plus one ternary term fitted here | Mohan et al. 2018 DSC melting point, 387 degC, doi:10.1016/j.enconman.2018.04.100 |
| `HALITE` | CEF | as in NaCl-KCl | as in NaCl-KCl | - |
| `MGCL2_SOLID` | stoichiometric | as in NaCl-MgCl<sub>2</sub> | none | - |
| `KMGCL3` | stoichiometric | as in KCl-MgCl<sub>2</sub> | as in KCl-MgCl<sub>2</sub> | - |

The liquid uses the modified quasichemical model in the quadruplet approximation (MQMQA) of Pelton et al. (2000) and Pelton and Chartrand (2001), doi:10.1007/s11663-000-0103-2 and doi:10.1007/s11661-001-0226-3.

## Calculation domain

- **Fitted data.** The three binaries, plus one ternary datum, the melting point of 660 K (387 degC) measured by Mohan et al. (2018). The composition of that point is their FactSage eutectic, not a measurement. The model melts there at 666 K.
- **Recommended temperature range.** 298.15-1150 K. This is our judgment from the data and end-member ranges above, not a fitted limit.
- **Composition.** The ternary interior is the three binaries combined with one fitted ternary term. Only the one melting point checks it.
- **End members.** As in the three binaries.
- **Pressure.** 1 bar (0.1 MPa) standard state, as in the Robie and Hemingway, JANAF and CODATA tables the end members come from. No volume terms, so the energies do not depend on pressure. The fitted measurements were made at 1 atm.
- **Gas.** No gas phase. Vaporization of the chlorides is not modeled.
- **Above 6000 K.** Every end-member function in the file ends its last interval at 6000 K. That limit belongs to the file format and says nothing about validity. Above it the codes differ. Hephaestus v0.8.1 carries the last range on and logs the use. In pycalphad 0.11.2 the liquid end members fall to zero while the stoichiometric solids carry on (checked on Al2O3-SiO2.dat at 6100 K). No calculation with this database is meaningful anywhere near 6000 K.
- **Below 298.15 K.** The end-member data begin at 298.15 K. The .dat gives no lower limit, so the uTDB writes 0.01 K, which only marks a limit the source did not give.

## Known limits

- One ternary datum.
- Liquid C<sub>p</sub> approximately 20% low.
- The eutectic liquid heat capacity is 0.94 J/(g K) compared with 1.18 J/(g K) measured.

## Where the v0.8.1 note differs from the file

- We found no disagreement.

License CC BY-SA 4.0, Odinzen LLC.
