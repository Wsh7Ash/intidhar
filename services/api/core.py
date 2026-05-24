"""Domain logic for the Intidhar runnable MVP.

The implementation is intentionally simulation-first and uses only synthetic
data. It is small enough for local tests while preserving the core domain
invariants documented for this repository.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math


PROJECT = json.loads(r'''
{
  "slug": "intidhar",
  "title": "Intidhar",
  "tagline": "Sandbox-first geospatial hazard alerting and emergency drill coordination.",
  "description": "Drill-mode multi-hazard alerting, geofencing, and emergency exercise platform.",
  "commit": "feat: initialize Intidhar drill-mode early warning MVP",
  "ui": "eoc-dashboard",
  "banner": "EXERCISE / تمرين - DRILL MODE ONLY",
  "domain": "multi-hazard drill alerting",
  "endpoints": [
    "POST /v1/observations/mock",
    "GET /v1/hazards/current",
    "POST /v1/alerts",
    "POST /v1/alerts/{id}/evaluate",
    "POST /v1/alerts/{id}/approve-drill",
    "POST /v1/alerts/{id}/simulate-publish",
    "POST /v1/drills",
    "GET /v1/drills/{id}/timeline"
  ],
  "tables": [
    "hazard_sources",
    "sensor_observations",
    "areas",
    "alert_templates",
    "alerts",
    "alert_approvals",
    "simulated_deliveries",
    "drills",
    "drill_events",
    "audit_logs"
  ],
  "roadmap": [
    "CAP adapter",
    "LoRa simulator",
    "accessibility audit",
    "local-language template review",
    "scenario Monte Carlo runner",
    "agency approval workflow extension"
  ]
}
''')
SEED = json.loads(r'''
{
  "scenario": "Wadi Al-Nur flash flood drill",
  "hazard_sources": [
    {
      "id": "rain-gauge-wn-1",
      "type": "rainfall",
      "area": "Wadi Al-Nur"
    },
    {
      "id": "level-bridge-3",
      "type": "water_level",
      "area": "Wadi Al-Nur"
    },
    {
      "id": "plume-sim-piz",
      "type": "industrial_plume",
      "area": "Port Industrial Zone"
    }
  ],
  "observations": [
    {
      "source_id": "rain-gauge-wn-1",
      "type": "rainfall",
      "value_mm_h": 58,
      "quality": "synthetic"
    },
    {
      "source_id": "level-bridge-3",
      "type": "water_level",
      "value_m": 2.8,
      "quality": "synthetic"
    },
    {
      "source_id": "plume-sim-piz",
      "type": "industrial_plume",
      "ppm": 9,
      "quality": "synthetic"
    }
  ],
  "areas": [
    {
      "id": "area-wn",
      "name": "Wadi Al-Nur",
      "polygon": "synthetic-demo"
    }
  ],
  "templates": {
    "en": "EXERCISE: Flash-flood drill for {area}. Move to higher ground in the simulation.",
    "ar": "تمرين: محاكاة فيضان مفاجئ في {area}. انتقل إلى منطقة مرتفعة ضمن التمرين.",
    "ur": "EXERCISE: {area} کے لیے سیلابی مشق۔",
    "tl": "EXERCISE: Drill sa pagbaha para sa {area}.",
    "ml": "EXERCISE: {area} വെള്ളപ്പൊക്ക അഭ്യാസം."
  }
}
''')


def demo_state():
    return copy.deepcopy(SEED)


def summary():
    state = demo_state()
    counts = {key: len(value) for key, value in state.items() if isinstance(value, list)}
    return {
        "project": PROJECT["title"],
        "slug": PROJECT["slug"],
        "tagline": PROJECT["tagline"],
        "banner": PROJECT["banner"],
        "domain": PROJECT["domain"],
        "counts": counts,
        "endpoints": PROJECT["endpoints"],
        "synthetic": True,
    }


def classify_hazard(observation):
    if observation.get("type") == "rainfall":
        value = observation.get("value_mm_h", 0)
        return "severe" if value >= 45 else "watch" if value >= 20 else "normal"
    if observation.get("type") == "water_level":
        value = observation.get("value_m", 0)
        return "severe" if value >= 2.5 else "watch" if value >= 1.4 else "normal"
    if observation.get("type") == "industrial_plume":
        value = observation.get("ppm", 0)
        return "severe" if value >= 20 else "watch" if value >= 8 else "normal"
    return "normal"


def render_alert_template(language, hazard, area):
    template = SEED["templates"].get(language, SEED["templates"]["en"])
    return template.format(hazard=hazard, area=area)


def approve_for_drill(alert):
    if alert.get("mode") != "DRILL":
        raise ValueError("Only DRILL alerts can be approved in the MVP")
    approved = dict(alert)
    approved["status"] = "approved-for-drill"
    approved["exercise_marker"] = "EXERCISE / تمرين"
    return approved


def simulate_delivery(alert, channels=("cell_broadcast_mock", "fm_mock", "signboard_mock", "mesh_mock")):
    return [{"channel": channel, "status": "simulated-delivered", "exercise": True, "alert_id": alert["id"]} for channel in channels]


def run_demo(payload=None):
    observations = SEED["observations"]
    severities = [classify_hazard(item) for item in observations]
    alert = approve_for_drill({"id": "alert-demo-1", "mode": "DRILL", "area": "Wadi Al-Nur", "severity": max(severities)})
    return {"severities": severities, "message_ar": render_alert_template("ar", "flood", "Wadi Al-Nur"), "deliveries": simulate_delivery(alert)}


def handle_endpoint(path, method, payload=None):
    if path in ('/health', '/ready'):
        return {"status": "ok", "project": PROJECT["slug"], "synthetic": True}
    if path in ('/api/v1/summary', '/v1/summary'):
        return summary()
    if path in ('/api/v1/samples', '/v1/samples'):
        return demo_state()
    if path in ('/api/v1/demo/run', '/v1/demo/run'):
        return run_demo(payload or {})
    return {
        "status": "mock-adapter",
        "message": "Endpoint is documented for the MVP contract and returns synthetic demo data.",
        "path": path,
        "method": method,
        "project": PROJECT["slug"],
        "payload": payload or {},
    }
