# EV Range Predictor

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/airx38/MCEN-1030-ev-range-project/blob/main/main.ipynb)

A physics-based Python model that predicts an electric vehicle's energy use and range on the EPA city (UDDS) and highway (HWFET) drive cycles from basic vehicle specs, calibrated against fueleconomy.gov data.

## How to run
**Start with `main.ipynb`.** It has an interactive what-if tool (sliders), example results, and a sensitivity study.

**In Colab (easiest):** click the button above and run the cells from the top. The first code cell clones this repo, and no installs are needed.

**Locally:** requires Python 3.9+.

    pip install -r requirements.txt
    jupyter notebook main.ipynb

(Skip the first code cell, which is the Colab `git clone`, if you already have the repo.)

**Packages:** numpy, pandas, scipy, matplotlib, requests, ipywidgets (all in `requirements.txt`).

**Where the data goes:** nothing to download by hand. The EPA drive cycles are fetched from epa.gov when `src/predict.py` loads (internet connection required), and EPA efficiency values come from the fueleconomy.gov API during calibration. Vehicle specs and their sources are in `data/vehicles/vehicles.json`.

## How it works
At each second of a drive cycle the model computes air drag, rolling resistance, and acceleration force, converts it to battery power using a drivetrain efficiency (when driving) and a regen fraction (when braking), and sums over the cycle to get kWh per mile. Range is usable battery kWh divided by kWh per mile.

## Files
- `main.ipynb`: demo of the what-if tool, sensitivity study, and sliders
- `src/cycles.py`: loads EPA drive cycles
- `src/physics.py`: `simulate` (energy per mile) and `range_miles`
- `src/predict.py`: `predict(mass, cd, area, crr, battery_kwh)`, the what-if tool
- `src/sweep.py`: sensitivity study
- `data/vehicles/vehicles.json`: vehicle specs with sources and dates
- `scratch_vincent.ipynb`: calibration and validation work
- `spec_history.md`: dated history of specs and prompts

## Calibration and validation
`eta_drive` = 0.7667 and `regen_frac` = 0.8394 were fit to EPA unadjusted city and highway values for four cars. These are *effective* values that absorb losses the model leaves out.

| Car | City error | Highway error |
|---|---|---|
| Model 3 LR AWD | -5.9% | -2.1% |
| Model Y LR AWD | -5.0% | -0.2% |
| Rivian R1S | +1.5% | +2.5% |
| Ioniq 5 | +6.7% | -4.5% |
| **Chevrolet Bolt (held out to test against)** | **+0.7%** | **+5.0%** |

## Limitations
- Compared against EPA *unadjusted* values, so ranges exceed EPA label ranges.
- Rolling resistance (0.009) is assumed for all cars, and frontal area is estimated as 0.85 x width x height.
- Only one held-out car. A Porsche Taycan was tested early but excluded because its spec sources could not be verified.
- Best for cars similar to those in the fit (roughly 1,600 to 3,200 kg), and better for relative what-if changes than for absolute predictions of very different vehicles.
