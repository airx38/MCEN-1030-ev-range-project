# sensitivity study: change each parameter and see the effect on energy use
from src.predict import predict

def sensitivity(base, change=-0.10):
    b = predict(**base)
    results = {}
    for p in ["mass", "cd", "area", "crr"]:
        changed = dict(base)
        changed[p] *= (1 + change)
        r = predict(**changed)
        results[p] = (100 * (r["city_kwh_per_mile"] / b["city_kwh_per_mile"] - 1),
                      100 * (r["hwy_kwh_per_mile"] / b["hwy_kwh_per_mile"] - 1))
    return results
