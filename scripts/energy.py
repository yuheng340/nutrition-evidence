"""Adult REE and maintenance EER scenarios. Read JSON on stdin, no storage."""
from math import isfinite
import json
import sys

# Health Canada energy equations, age >=19; coefficients for intercept, age, cm, kg.
EER = {
    "F": [(584.90,-7.01,5.72,11.71), (575.77,-7.01,6.60,12.14),
          (710.25,-7.01,6.54,12.34), (511.83,-7.01,9.07,12.56)],
    "M": [(753.07,-10.83,6.50,14.10), (581.47,-10.83,8.30,14.94),
          (1004.82,-10.83,6.52,15.91), (-517.88,-10.83,15.61,19.11)]
}
LEVELS = ["inactive","low_active","active","very_active"]

def estimate(sex, age, cm, kg, level, extra_minutes=0, met=None, replaced_met=1.0):
    if sex not in EER or level not in LEVELS:
        raise ValueError("Check equation group and activity level")
    for number in [age, cm, kg, extra_minutes, replaced_met] + ([] if met is None else [met]):
        if type(number) not in (int, float) or not isfinite(number):
            raise ValueError("Use finite numbers")
    if not (19 <= age <= 78 and 100 <= cm <= 250 and 25 <= kg <= 350):
        raise ValueError("Check adult equation scope and metric units")
    if not (0 <= extra_minutes <= 1440 and replaced_met >= 1):
        raise ValueError("Check activity duration or baseline MET")
    if (extra_minutes and (met is None or met < replaced_met)) or (not extra_minutes and met is not None):
        raise ValueError("Supply both additional activity minutes and valid MET")
    ree = 10*kg + 6.25*cm - 5*age + (-161 if sex == 'F' else 5)
    a,b,c,d = EER[sex][LEVELS.index(level)]
    daily = a + b*age + c*cm + d*kg
    net = (met-replaced_met)*kg*extra_minutes/60 if extra_minutes else 0
    return dict(ree_kcal=round(ree,1), maintenance_kcal=round(daily,1),
                extra_estimate_kcal=round(net,1), scenario_kcal=round(daily+net,1))

if __name__ == "__main__":
    try:
        print(json.dumps(estimate(**json.load(sys.stdin))))
    except (TypeError, ValueError) as error:
        sys.exit(str(error))
