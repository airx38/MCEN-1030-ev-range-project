# what-if tool: predict energy use and range for a vehicle
from src.cycles import load_cycle
from src.physics import simulate, range_miles

CITY_URL = "https://www.epa.gov/sites/default/files/2015-10/uddscol.txt"
HWY_URL  = "https://www.epa.gov/sites/default/files/2015-10/hwycol.txt"

# fitted on Model 3, Model Y, Rivian R1S, Ioniq 5 (effective values)
ETA_DRIVE = 0.7667
REGEN_FRAC = 0.8394

_, V_CITY = load_cycle(CITY_URL)
_, V_HWY = load_cycle(HWY_URL)

def predict(mass, cd, area, crr, battery_kwh, eta_drive=ETA_DRIVE, regen_frac=REGEN_FRAC):
    """mass in kg, area in m^2, battery in usable kWh. Returns unadjusted values."""
    city = simulate(V_CITY, 1, mass, cd, area, crr, eta_drive, regen_frac)
    hwy = simulate(V_HWY, 1, mass, cd, area, crr, eta_drive, regen_frac)
    return {
        "city_kwh_per_mile": city,
        "hwy_kwh_per_mile": hwy,
        "city_range_miles": range_miles(battery_kwh, city),
        "hwy_range_miles": range_miles(battery_kwh, hwy),
    }
