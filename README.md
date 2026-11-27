# WattWise Beta — Smart Building Energy Simulator

A small, browser-based prototype for the ESC IME CCA1 topic **IoT Platforms for Smart-Building Energy Monitoring**.

WattWise Beta simulates four building zones, lets you control their appliances, estimates energy demand, highlights avoidable usage in unoccupied rooms, and demonstrates a one-click optimization action.

> **Important:** This is a demonstration simulator. It is not connected to real meters or sensors. Dashboard readings and sample data are illustrative, not experimental findings.

## Run the dashboard

No installation is required.

1. Download or clone this repository.
2. Open `index.html` in a modern browser.
3. Use the room/device switches to change the simulated building.
4. Try **Optimize building**, **Randomize scenario**, and the tariff control under **Insights**.

## Included components

- `index.html` — self-contained responsive dashboard (HTML, CSS, JavaScript)
- `tools/energy_calculator.c` — command-line calculator for device energy and estimated cost
- `tools/analyze_readings.py` — small CSV analyzer for simulated room readings
- `data/sample_readings.csv` — example readings used by the Python analyzer

## Run the C calculator

With GCC installed:

```bash
gcc tools/energy_calculator.c -o energy_calculator
./energy_calculator
```

On Windows, run `energy_calculator.exe` after compiling:

```powershell
gcc tools/energy_calculator.c -o energy_calculator.exe
.\energy_calculator.exe
```

## Run the Python analyzer

Python 3.9+; no third-party packages required:

```bash
python tools/analyze_readings.py
```

Or provide another CSV path:

```bash
python tools/analyze_readings.py path/to/readings.csv
```

Required CSV columns: `room, occupancy, ac_kw, lights_kw, computers_kw`.

## Current assumptions

- Device power ratings are illustrative fixed values for a classroom demo.
- The dashboard uses a configurable sample tariff, initially ₹8/kWh. This is not a claim about any particular electricity provider's tariff.
- Daily energy is a simulated counter; it should not be presented as measured building consumption.
- The optimize action switches off devices in unoccupied rooms and estimates the resulting load reduction.

## Suggested next upgrades

1. Convert the frontend JavaScript to TypeScript and split it into reusable components.
2. Add CSV export for dashboard readings.
3. Connect the browser dashboard to a small Python API.
4. Replace simulated values with ESP32 / smart-meter data if hardware becomes available.

## Team contribution ideas

- C simulator/calculator and device model
- Python analytics and sample datasets
- Dashboard UI, controls, and charts
- Testing, documentation, design, and integration

Contributions should reflect actual work. Use feature branches and pull requests so every teammate can review and understand the whole project.
