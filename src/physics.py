# physics model: energy use of an EV over a drive cycle
import numpy as np

RHO = 1.225   # air density, kg/m^3
G = 9.81      # gravity, m/s^2

def simulate(v, dt, mass, cd, area, crr, eta_drive, regen_frac):
    a = np.gradient(v, dt)                       # acceleration at each second
    force = 0.5*RHO*cd*area*v**2 + crr*mass*G + mass*a # The force the car has to push with: 0.5*RHO*cd*area*v**2 is air drag, crr*mass*G is tire rolling resistance, mass*a is the force to speed up
    p_wheel = force * v                          # power at the wheels, watts
    p_batt = np.where(p_wheel >= 0,
                      p_wheel / eta_drive,       # driving: battery supplies more than wheels get
                      p_wheel * regen_frac)      # braking: battery gets some back
    kwh = np.sum(p_batt) * dt / 3.6e6
    miles = np.sum(v) * dt / 1609.344
    return kwh / miles
    
def range_miles(battery_kwh, kwh_per_mile):
    return battery_kwh / kwh_per_mile
