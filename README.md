# Test Monitoring Dashboard — Demo

A demo version of a real-time monitoring dashboard for server test units,
built with Python and Flask.

> **Demo data only.** This repository contains no company information, no
> internal APIs or endpoints, and no unit serial numbers. Every unit shown
> is generated sample data, identified only by model, station, and status.

## What it shows

- Live-style status summary: total, running, passed, failed, hung, and alert counts
- Major failure breakdown by symptom
- Unit cards and a unit table with search and status/model/station filters
- Passed-this-week chart with per-day filtering
- A detail panel for each unit (status, model, station, symptom, timing)
- Background refresh every 60 seconds with filters preserved

## How it works

- `app.py` — Flask server. Serves the dashboard and a `/api/demo/units`
  endpoint that returns generated sample units. In a production setting
  this endpoint would be replaced by a real test-system data source.
- `demo_data.py` — Generates deterministic sample units. No serial
  numbers are generated or displayed anywhere.
- `static/dashboard.html` — Single-page light-theme dashboard with a
  status summary rail, unit cards/table toggle, and detail panel.
- A recorder-style pass history is simulated in memory so the
  passed-this-week view works without any real data.

## Run it

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000

## Tests

```bash
python -m pytest tests/
```

## Author

Yashwanth Poola — Test Engineer, Nashville, TN
[github.com/YashwanthPoola](https://github.com/YashwanthPoola) ·
[linkedin.com/in/yashwanthpoola](https://www.linkedin.com/in/yashwanthpoola/)
