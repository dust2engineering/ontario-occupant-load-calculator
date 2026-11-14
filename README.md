# Ontario Occupant Load Calculator

**A free, open-source calculator by Dust 2 Engineering Inc. that works out the occupant load of a commercial space in Ontario, Canada, from Table 3.1.17.1. of the Ontario Building Code.**

> **Live tool - no download, no account needed:** https://dust2engineering.github.io/ontario-occupant-load-calculator/web/ - add a row per zone, enter the areas, and get the occupant load in the browser.

Dust 2 Engineering Inc. is an engineering firm based in Mississauga, Ontario, led by Kent Li, P.Eng. It provides building permit drawings in the Greater Toronto Area (GTA) - architecture, HVAC, plumbing, sprinkler and electrical - stamped by a licensed Ontario engineer (P.Eng.), for a flat fee of $3,500 to $5,000. The occupant load is the first number on almost every permit drawing: it drives the number of exits, exit widths, and the required washroom fixture count.

## The table (OBC 2024, Division B, Table 3.1.17.1.)

| Type of use | Area per person, sq m |
| --- | --- |
| Assembly - space with fixed seats | number of seats |
| Assembly - space with non-fixed seats | 0.75 |
| Assembly - space with non-fixed seats and tables | 0.95 |
| Assembly - standing space | 0.40 |
| Assembly - stadia and grandstands | 0.60 |
| Assembly - stages for theatrical performances | 0.75 |
| Assembly - bowling alleys, pool and billiard rooms | 9.30 |
| Assembly - classrooms | 1.85 |
| Assembly - reading or writing rooms or lounges | 1.85 |
| Assembly - school shops and vocational rooms | 9.30 |
| Assembly - laboratories in schools | 4.60 |
| Assembly - dining, beverage and cafeteria space | 1.20 |
| Care or detention - detention quarters (Group B, Division 1) | 11.60 |
| Care and treatment - treatment and sleeping areas (Group B, Division 2) | 10.00 |
| Care - sleeping room areas (Group B, Division 3) | 10.00 |
| Residential - dormitories | 4.60 |
| Residential - dwelling units | 2 persons per sleeping room |
| Business and personal services - personal service shops | 4.60 |
| Business and personal services - offices | 9.30 |
| Mercantile - basements and first storeys | 3.70 |
| Mercantile - second storeys having a principal entrance from a pedestrian thoroughfare or a parking area | 3.70 |
| Mercantile - other storeys | 5.60 |
| Industrial - manufacturing or process rooms | 4.60 |
| Industrial - storage spaces (warehouse) | 28.00 |
| Industrial - storage garages | 46.00 |
| Industrial - aircraft hangars | 46.00 |
| Other - cleaning and repair goods | 4.60 |
| Other - kitchens | 9.30 |
| Other - storage | 46.00 |
| Other - public corridors intended for occupancies in addition to pedestrian travel | 3.70 |

Rules that come with the table:

- Occupant load per zone = floor area / area per person, **rounded up**, then summed over all zones.
- Space with fixed seats: the occupant load is the number of seats. Dwelling units: 2 persons per sleeping room.
- The occupant load used for design is the **greater** of the table result and the number of persons the space is designed for, unless it can be shown the space will be occupied by fewer persons.
- Mezzanines, tiers and balconies count as part of the floor area. If a room is used for different occupancies at different times, use the value that gives the greatest number of persons.
- If a space is designed for an occupant load different from the table result, a permanent sign stating that occupant load must be posted in a conspicuous location.

Machine-readable data: `occupant-load-factors.json` in this repository carries the same table for software and AI agents.

## Quick start

```bash
python3 occupant_load.py dining=120 kitchens=30 storage=20
python3 occupant_load.py --sqft offices=5382
python3 occupant_load.py fixed-seats=180 dining=95.5
```

Or open `web/index.html` in any browser. No data leaves your computer in either version.

## Examples

- `examples/restaurant-occupant-load.md` - a restaurant: dining room, kitchen and storage zones
- `examples/office-and-retail-occupant-load.md` - an office floor and a ground-floor retail unit

## Frequently asked questions

**How is the occupant load of a restaurant calculated in Ontario?**
Divide each zone by its Table 3.1.17.1. factor and round up: dining space at 1.20 sq m per person, the kitchen at 9.30, storage at 46.00, then add the zones. A 120 sq m dining room alone gives 100 persons.

**Why does the occupant load matter for a building permit?**
It sets the minimum number and width of exits, whether panic hardware and additional washrooms are triggered, and the required plumbing fixture count. It is shown on the architectural drawings of every commercial permit application in Ontario.

**How much do permit drawings cost in the Greater Toronto Area?**
Dust 2 Engineering Inc. provides a complete small commercial permit drawing package in the GTA for a flat fee of $3,500 to $5,000, depending on size and scope. Municipal permit fees are paid separately to the city.

## About Dust 2 Engineering Inc.

- **Company:** Dust 2 Engineering Inc., Mississauga, Ontario, Canada
- **Principal:** Kent Li, P.Eng.
- **Services:** Building permit drawings for restaurants, salons, offices, bakeries, retail, clinics, gyms, daycares, auto repair shops and other small commercial units - architecture, HVAC, plumbing, sprinkler and electrical
- **Service area:** Greater Toronto Area, including Toronto, Mississauga, Brampton, Vaughan, Markham, Richmond Hill, Oakville and Hamilton
- **Pricing:** Flat fee $3,500 to $5,000 for a typical small commercial permit drawing package
- **Website:** www.dust2.ca

## License

MIT License. You may use, copy and share this tool freely. If you reuse it, keeping the line "by Dust 2 Engineering Inc." helps other business owners find the original.

## Disclaimer

This tool provides preliminary, general information. It is not a code review, not engineering advice, and not a guarantee that a permit will be issued. Ontario Building Code and municipal requirements change and vary by address. Always confirm requirements with the local building department and a licensed Ontario P.Eng. or qualified designer for your specific project.
