import asyncio

from copy import deepcopy

import pytest
from fastapi.testclient import TestClient
from backend import main


# Prepare an independent environment for every test
@pytest.fixture
def isolated_state(monkeypatch):

    monkeypatch.setattr(main, "devices", deepcopy(main.devices))
    monkeypatch.setattr(
        main, "automation_rules", deepcopy(main.automation_rules)
    )
    monkeypatch.setattr(main, "automation_history", [])
    monkeypatch.setattr(main, "motion_tasks", {})


@pytest.fixture
def client(isolated_state):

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

# TEST 4 and 5: Verify timeout behavior in both modes
@pytest.mark.parametrize(
    "enabled,initial_status,expected_status",
    [
        (True, "off", "off"),
        (False, "on", "on")
    ]
)
def test_motion_timeout(
    isolated_state,
    monkeypatch,
    enabled,
    initial_status,
    expected_status
):

    get_motion_rule()["enabled"] = enabled
    get_light()["status"] = initial_status

    # Avoid waiting 10 seconds during testing
    monkeypatch.setattr(main, "MOTION_TIMEOUT", 0)

    async def scenario():

        await main.trigger_sensor(18)

        # Wait for the automatic timer to finish
        await main.motion_tasks[18]

        sensor = next(
            device for device in main.devices
            if device["id"] == 18
        )

        assert sensor["status"] == "inactive"
        assert get_light()["status"] == expected_status
        assert 18 not in main.motion_tasks

    asyncio.run(scenario())


# TEST 6: Prevent cancelled timers from deleting newer timers
def test_motion_timer_restart(isolated_state):

    get_motion_rule()["enabled"] = True
    get_light()["status"] = "off"

    async def scenario():

        await main.trigger_sensor(18)
        first_task = main.motion_tasks[18]

        # Allow the first timer to start
        await asyncio.sleep(0)

        await main.trigger_sensor(18)
        second_task = main.motion_tasks[18]

        await asyncio.gather(
            first_task, return_exceptions=True
        )

        assert first_task is not second_task
        assert main.motion_tasks[18] is second_task
        assert get_light()["status"] == "on"

        await main.clear_sensor(18)

        await asyncio.gather(
            second_task, return_exceptions=True
        )

        assert 18 not in main.motion_tasks

    asyncio.run(scenario())