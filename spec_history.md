# Spec history

*This file was assembled on 12/2/2026, not kept live during the project. Dates come from the repo's commit history, Colab revision history, and chat timestamps; entries marked with a date range are approximate. The git history of this repo is the contemporaneous record.*

## Part 1: How the project spec changed

| Date | Spec / decision | What changed |
|---|---|---|
| Early Nov (see commit history for `Project Proposal` and `Project Scope`) | **Original spec:** physics-based Python model of EV energy use, checked against EPA data. Core goal: a what-if tool (inputs: vehicle parameters; outputs: energy per mile and range). Stretch goal: sliders. Data: EPA drive cycles (UDDS, HWFET), fueleconomy.gov API, manufacturer specs. Standards: JSON, sweeping. | Starting point |
| 11/12 | Repo structure: `src/` modules, `data/vehicles/`, `requirements.txt`, `.gitignore`. Workflow: prototype in Colab, move working functions into `src/`. | Plan became a concrete layout |
| 11/12 | Drive cycle loader written and checked (UDDS: 1370 s, 7.45 mi). | First working piece |
| 11/12 to 11/17 | Physics model (`simulate`) and `range_miles`; HWFET loaded with the same function (766 s, 10.26 mi); fitting method tested on synthetic targets (recovered the hidden values). | Core model working |
| 11/17 to 12/1 | **Decision:** compare against EPA *unadjusted* values (UCity, UHighway, converted with 33.705 kWh/gal) rather than label values, because the model has no real-world adjustment. | Targets defined |
| 12/1 | Spec sheet corrected: mass conversion error fixed (lb to kg), frontal area changed to 0.85 x width x height. **Decision:** fit only `eta_drive` and `regen_frac`; rolling resistance assumed at 0.009. | Inputs made consistent |
| 12/1 | First fit on Model 3 + Model Y (errors under 1%); early held-out tests on Taycan (about -23%), Rivian, and Ioniq 5. | First validation |
| 12/1 | **Decision:** refit on four cars (Model 3, Model Y, Rivian R1S, Ioniq 5) and hold out the Chevrolet Bolt as the test. Taycan dropped because spec sources could not be verified. Fitted values: `eta_drive` 0.7667, `regen_frac` 0.8394. | Broader calibration, true held-out test |
| 12/1 to 12/2 | `src/predict.py` (what-if tool), `src/sweep.py` (sensitivity study), and `data/vehicles/vehicles.json` added. | Core goal delivered |
| 12/2 | Tested from a clean notebook; `main.ipynb` with sliders and explanations (stretch goal), README, requirements. | Stretch goal delivered |

## Part 2: AI prompts used (Claude), paraphrased

| Date | Prompt (summary) | What it led to |
|---|---|---|
| 11/12 | Pasted project scope and proposal; asked how to start and how to collaborate on GitHub | Repo structure, git workflow, work split |
| 11/12 | Asked how git relates to how the code fits together, and how `.py` files work compared to a notebook | Explanation of imports and the notebook-to-`.py` workflow |
| 11/17 | Asked how to get EPA values and vehicle specs (Cd, etc.), and where to find them | API lookup cells, advice on spec sources |
| 12/1 | Shared teammate's spec sheet; asked about frontal area and how to fit on more cars | Caught the mass-conversion error; multi-car fit code |
| 12/1 to 12/2 | Asked how to move everything into GitHub and make it a usable tool | `predict.py`, `sweep.py`, notebook layout, README |
