import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app
from demo_data import generate_passed_history, generate_units


def test_units_have_no_serial_numbers():
    for unit in generate_units():
        assert "serial" not in unit
        assert set(unit) == {
            "id", "model", "station", "status", "symptom",
            "location", "started_at", "updated_at",
        }


def test_passed_history_has_no_serial_numbers():
    for record in generate_passed_history():
        assert "serial" not in record


def test_api_summary_matches_units():
    client = app.test_client()
    data = client.get("/api/demo/units").get_json()
    assert data["demo"] is True
    assert data["total"] == len(data["units"])
    assert sum(data["summary"].values()) == data["total"]
