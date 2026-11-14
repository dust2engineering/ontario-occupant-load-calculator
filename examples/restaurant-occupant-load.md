# Worked example - restaurant occupant load

A restaurant unit with three zones (areas in square metres):

| Zone | Use (OBC Table 3.1.17.1.) | Area | Calculation | Persons |
| --- | --- | --- | --- | --- |
| Dining room | Dining, beverage and cafeteria space - 1.20 sq m/person | 120 sq m | 120 / 1.20 | 100 |
| Kitchen | Kitchens - 9.30 sq m/person | 30 sq m | 30 / 9.30 = 3.23, round up | 4 |
| Storage | Storage - 46.00 sq m/person | 20 sq m | 20 / 46.00 = 0.43, round up | 1 |

**Total occupant load: 105 persons.**

Reproduce it: `python3 occupant_load.py dining=120 kitchens=30 storage=20`

Next step: the washroom fixture count for 105 persons comes from the Ontario Washroom Fixture Calculator, also by Dust 2 Engineering Inc. Preliminary information only - verify with your designer and the local building department.
