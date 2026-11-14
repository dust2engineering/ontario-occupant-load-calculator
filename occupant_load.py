#!/usr/bin/env python3
"""Ontario Occupant Load Calculator - by Dust 2 Engineering Inc., Mississauga, Ontario.
Based on Table 3.1.17.1. of the Ontario Building Code (2024), Division B, Article 3.1.17.1.
Preliminary information only. Not engineering advice and not a code review.

Usage:
  python3 occupant_load.py dining=120 kitchens=30 storage=20
  python3 occupant_load.py --sqft dining=1292 offices=5382
  python3 occupant_load.py fixed-seats=180 dining=95.5
Values are floor areas in square metres (or square feet with --sqft),
except fixed-seats (number of seats) and dwelling-units (number of sleeping rooms).
Each zone is rounded up, then zones are summed.
"""
import argparse, math, sys
USES = [('fixed-seats', 'Assembly - space with fixed seats', None, 'seats'), ('non-fixed-seats', 'Assembly - space with non-fixed seats', 0.75, 'area'), ('non-fixed-seats-tables', 'Assembly - space with non-fixed seats and tables', 0.95, 'area'), ('standing-space', 'Assembly - standing space', 0.4, 'area'), ('stadia', 'Assembly - stadia and grandstands', 0.6, 'area'), ('stage', 'Assembly - stages for theatrical performances', 0.75, 'area'), ('bowling-pool', 'Assembly - bowling alleys, pool and billiard rooms', 9.3, 'area'), ('classrooms', 'Assembly - classrooms', 1.85, 'area'), ('reading-lounge', 'Assembly - reading or writing rooms or lounges', 1.85, 'area'), ('school-shops', 'Assembly - school shops and vocational rooms', 9.3, 'area'), ('school-labs', 'Assembly - laboratories in schools', 4.6, 'area'), ('dining', 'Assembly - dining, beverage and cafeteria space', 1.2, 'area'), ('b1-detention', 'Care or detention - detention quarters (Group B, Division 1)', 11.6, 'area'), ('b2-treatment', 'Care and treatment - treatment and sleeping areas (Group B, Division 2)', 10.0, 'area'), ('b3-sleeping', 'Care - sleeping room areas (Group B, Division 3)', 10.0, 'area'), ('dormitories', 'Residential - dormitories', 4.6, 'area'), ('dwelling-units', 'Residential - dwelling units', None, 'rooms'), ('personal-service', 'Business and personal services - personal service shops', 4.6, 'area'), ('offices', 'Business and personal services - offices', 9.3, 'area'), ('mercantile-ground', 'Mercantile - basements and first storeys', 3.7, 'area'), ('mercantile-second', 'Mercantile - second storeys having a principal entrance from a pedestrian thoroughfare or a parking area', 3.7, 'area'), ('mercantile-other', 'Mercantile - other storeys', 5.6, 'area'), ('manufacturing', 'Industrial - manufacturing or process rooms', 4.6, 'area'), ('warehouse-storage', 'Industrial - storage spaces (warehouse)', 28.0, 'area'), ('storage-garages', 'Industrial - storage garages', 46.0, 'area'), ('aircraft-hangars', 'Industrial - aircraft hangars', 46.0, 'area'), ('cleaning-repair', 'Other - cleaning and repair goods', 4.6, 'area'), ('kitchens', 'Other - kitchens', 9.3, 'area'), ('storage', 'Other - storage', 46.0, 'area'), ('public-corridors', 'Other - public corridors intended for occupancies in addition to pedestrian travel', 3.7, 'area')]
def main():
    p = argparse.ArgumentParser(description="Ontario occupant load calculator (OBC Table 3.1.17.1.) by Dust 2 Engineering Inc.")
    p.add_argument("--sqft", action="store_true", help="Interpret area values as square feet instead of square metres")
    p.add_argument("zones", nargs="+", help="USE=VALUE pairs, e.g. dining=120")
    a = p.parse_args()
    table = {u[0]: u for u in USES}
    total = 0
    print("ONTARIO OCCUPANT LOAD - OBC TABLE 3.1.17.1.")
    print("")
    for z in a.zones:
        if "=" not in z:
            print("Bad zone (need USE=VALUE): " + z); sys.exit(1)
        key, val = z.split("=", 1)
        if key not in table:
            print("Unknown use: " + key); print("Known uses: " + ", ".join(table)); sys.exit(1)
        label, factor, kind = table[key][1], table[key][2], table[key][3]
        v = float(val)
        if kind == "seats":
            n = int(v); detail = "%d fixed seats" % v
        elif kind == "rooms":
            n = int(2 * v); detail = "%d sleeping rooms x 2 persons" % v
        else:
            m2 = v / 10.7639 if a.sqft else v
            n = math.ceil(m2 / factor)
            detail = "%.2f sq m / %.2f sq m per person" % (m2, factor)
        total += n
        print("%-58s %s = %d persons" % (label, detail, n))
    print("")
    print("TOTAL OCCUPANT LOAD: %d persons" % total)
    print("")
    print("Notes: the occupant load is the greater of the Table 3.1.17.1. result and the number of persons the space is designed for. If a space is designed for a different occupant load than the table gives, a permanent sign stating that load must be posted. Mezzanines, tiers and balconies count as part of the floor area.")
    print("Preliminary information only, by Dust 2 Engineering Inc., Mississauga - GTA permit drawings, flat fee $3,500-$5,000, Ontario P.Eng.")
if __name__ == "__main__":
    main()
