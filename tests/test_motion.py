from copy import deepcopy

import pytest
from fastapi.testclient import TestClient
from backend import main


# Prepare an independent environment for every test
@pytest.fixture
def client(monkeypatch):

    monkeypatch.setattr(main, "devices", deepcopy(main.devices))
    monkeypatch.setattr(
        main, "automation_rules", deepcopy(main.automation_rules)
    )
    monkeypatch.setattr(main, "automation_history", [])
    monkeypatch.setattr(main, "motion_tasks", {})

    with TestClient(main.app) as test_client:
        yield test_client


# Find the living room light
def get_light():

    return next(
        device for device in main.devices
        if device["room"] == "Living Room"
        and device["type"] == "light"
    )


# Find the motion automation rule
def get_motion_rule():

    return next(
        rule for rule in main.automation_rules
        if rule["id"] == 1
    )


# TEST 1: Motion lighting with automation enabled
def test_motion_automation_enabled(client):

    get_motion_rule()["enabled"] = True
    get_light()["status"] = "off"

    response = client.post("/api/sensors/18/trigger")

    assert response.status_code == 200
    assert response.json()["sensor"]["status"] == "active"
    assert get_light()["status"] == "on"

    response = client.post("/api/sensors/18/clear")

    assert response.status_code == 200
    assert response.json()["sensor"]["status"] == "inactive"
    assert get_light()["status"] == "off"
    assert 18 not in main.motion_tasks


# TEST 2: Preserve manual lighting when automation is disabled
def test_motion_automation_disabled(client):

    get_motion_rule()["enabled"] = False
    get_light()["status"] = "on"

    response = client.post("/api/sensors/18/trigger")

    assert response.status_code == 200
    assert response.json()["sensor"]["status"] == "active"
    assert response.json()["actions"] == []

    response = client.post("/api/sensors/18/clear")

    assert response.status_code == 200
    assert response.json()["sensor"]["status"] == "inactive"
    assert response.json()["actions"] == []
    assert get_light()["status"] == "on"
    assert 18 not in main.motion_tasks


# TEST 3: Clearing an inactive sensor must not affect lighting
def test_clear_inactive_sensor(client):

    get_motion_rule()["enabled"] = True
    get_light()["status"] = "on"

    response = client.post("/api/sensors/18/clear")

    assert response.status_code == 200
    assert response.json()["sensor"]["status"] == "inactive"
    assert get_light()["status"] == "on"