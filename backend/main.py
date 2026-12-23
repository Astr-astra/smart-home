from fastapi import FastAPI
from fastapi.responses import FileResponse
from backend.models import Device
import asyncio

app = FastAPI()
MOTION_TIMEOUT = 10
motion_tasks = {}


# ============================================================
# HOME PAGE
# ============================================================

@app.get("/")
def home():
    return FileResponse("frontend/index.html")
# 3D visualization page
@app.get("/visualizer")
def visualizer():
    return FileResponse("frontend/visualizer.html")

# ============================================================
# DEVICES
# ============================================================

devices = [

    # -------------------------
    # LIVING ROOM
    # -------------------------

    {
        "id": 1,
        "name": "Living Room Light",
        "room": "Living Room",
        "type": "light",
        "status": "off"
    },
    {
        "id": 2,
        "name": "Living Room AC",
        "room": "Living Room",
        "type": "air_conditioner",
        "status": "off"
    },
    {
        "id": 3,
        "name": "Living Room TV",
        "room": "Living Room",
        "type": "tv",
        "status": "off"
    },
    {
        "id": 18,
        "name": "Living Room Motion Sensor",
        "room": "Living Room",
        "type": "motion_sensor",
        "status": "inactive"
    },


    # -------------------------
    # BEDROOM 1
    # -------------------------

    {
        "id": 4,
        "name": "Bedroom 1 Light",
        "room": "Bedroom 1",
        "type": "light",
        "status": "off"
    },
    {
        "id": 5,
        "name": "Bedroom 1 AC",
        "room": "Bedroom 1",
        "type": "air_conditioner",
        "status": "off"
    },
    {
        "id": 19,
        "name": "Bedroom 1 Motion Sensor",
        "room": "Bedroom 1",
        "type": "motion_sensor",
        "status": "inactive"
    },


    # -------------------------
    # BEDROOM 2
    # -------------------------

    {
        "id": 6,
        "name": "Bedroom 2 Light",
        "room": "Bedroom 2",
        "type": "light",
        "status": "off"
    },
    {
        "id": 7,
        "name": "Bedroom 2 AC",
        "room": "Bedroom 2",
        "type": "air_conditioner",
        "status": "off"
    },
    {
        "id": 20,
        "name": "Bedroom 2 Motion Sensor",
        "room": "Bedroom 2",
        "type": "motion_sensor",
        "status": "inactive"
    },


    # -------------------------
    # BEDROOM 3
    # -------------------------

    {
        "id": 8,
        "name": "Bedroom 3 Light",
        "room": "Bedroom 3",
        "type": "light",
        "status": "off"
    },
    {
        "id": 9,
        "name": "Bedroom 3 AC",
        "room": "Bedroom 3",
        "type": "air_conditioner",
        "status": "off"
    },
    {
        "id": 21,
        "name": "Bedroom 3 Motion Sensor",
        "room": "Bedroom 3",
        "type": "motion_sensor",
        "status": "inactive"
    },


    # -------------------------
    # KITCHEN
    # -------------------------

    {
        "id": 10,
        "name": "Kitchen Light",
        "room": "Kitchen",
        "type": "light",
        "status": "off"
    },
    {
        "id": 11,
        "name": "Kitchen Smoke Sensor",
        "room": "Kitchen",
        "type": "smoke_sensor",
        "status": "active"
    },
    {
        "id": 22,
        "name": "Kitchen Motion Sensor",
        "room": "Kitchen",
        "type": "motion_sensor",
        "status": "inactive"
    },


    # -------------------------
    # DINING ROOM
    # -------------------------

    {
        "id": 12,
        "name": "Dining Room Light",
        "room": "Dining Room",
        "type": "light",
        "status": "off"
    },
    {
        "id": 23,
        "name": "Dining Room Motion Sensor",
        "room": "Dining Room",
        "type": "motion_sensor",
        "status": "inactive"
    },


    # -------------------------
    # BASEMENT
    # -------------------------

    {
        "id": 13,
        "name": "Basement Light",
        "room": "Basement",
        "type": "light",
        "status": "off"
    },
    {
        "id": 14,
        "name": "Basement Motion Sensor",
        "room": "Basement",
        "type": "motion_sensor",
        "status": "inactive"
    },


    # -------------------------
    # GARAGE
    # -------------------------

    {
        "id": 15,
        "name": "Garage Light",
        "room": "Garage",
        "type": "light",
        "status": "off"
    },
    {
        "id": 16,
        "name": "Garage Door Sensor",
        "room": "Garage",
        "type": "door_sensor",
        "status": "closed"
    },
    {
        "id": 24,
        "name": "Garage Motion Sensor",
        "room": "Garage",
        "type": "motion_sensor",
        "status": "inactive"
    },


    # -------------------------
    # ENTRANCE
    # -------------------------

    {
        "id": 17,
        "name": "Front Door Sensor",
        "room": "Entrance",
        "type": "door_sensor",
        "status": "closed"
    },
    {
        "id": 25,
        "name": "Entrance Motion Sensor",
        "room": "Entrance",
        "type": "motion_sensor",
        "status": "inactive"
    },
    {
        "id": 26,
        "name": "Entrance Light",
        "room": "Entrance",
        "type": "light",
        "status": "off"
    },
{
    "id": 27,
    "name": "Back Door Sensor",
    "room": "Entrance",
    "type": "door_sensor",
    "status": "closed"
},
{
    "id": 28,
    "name": "Patio Door Sensor",
    "room": "Dining Room",
    "type": "door_sensor",
    "status": "closed"
}
]


# ============================================================
# AUTOMATION RULES
# ============================================================

automation_rules = [

    {
        "id": 1,
        "name": "Motion Activated Lighting",

        "trigger": {
            "type": "motion_sensor"
        },

        "action": {
            "type": "turn on light"
        },

        "enabled": True
    },
{
    "id": 2,
    "name": "Door Security Alert",

    "trigger": {
        "type": "door_sensor",
        "event": "opened"
    },

    "action": {
        "type": "security_alert"
    },

    "enabled": True
},
{
    "id": 3,
    "name": "Smoke Safety Alert",

    "trigger": {
        "type": "smoke_sensor",
        "event": "detected"
    },

    "action": {
        "type": "safety_alert"
    },

    "enabled": True
}
]


# ============================================================
# AUTOMATION HISTORY
# ============================================================

automation_history = []


# ============================================================
# SYSTEM STATUS
# ============================================================

@app.get("/api/status")
def get_status():

    return {
        "status": "online"
    }


# ============================================================
# AUTOMATIONS
# ============================================================

@app.get("/api/automations")
def get_automations():

    return automation_rules


@app.post("/api/automations/{automation_id}/toggle")
def toggle_automation(automation_id: int):

    for rule in automation_rules:

        if rule["id"] == automation_id:

            rule["enabled"] = not rule["enabled"]

            return {
                "message": "Automation updated",
                "automation": rule
            }

    return {
        "error": "Automation not found"
    }


# ============================================================
# AUTOMATION HISTORY
# ============================================================

@app.get("/api/automation-history")
def get_automation_history():

    return automation_history


# ============================================================
# DEVICES API
# ============================================================

@app.get("/api/devices")
def get_devices():

    return devices
@app.get("/api/motion-sensors")
def get_motion_sensors():

    return [
        device
        for device in devices
        if device["type"] == "motion_sensor"
    ]
@app.get("/api/door-sensors")
def get_door_sensors():

    return [
        device
        for device in devices
        if device["type"] == "door_sensor"
    ]


# ============================================================
# HOME SUMMARY
# ============================================================

@app.get("/api/summary")
def get_summary():

    rooms = set(
        device["room"]
        for device in devices
    )

    devices_on = sum(
        1
        for device in devices
        if device["status"] == "on"
    )

    active_sensors = sum(
        1
        for device in devices
        if device["type"] == "motion_sensor"
        and device["status"] == "active"
    )

    closed_doors = sum(
        1
        for device in devices
        if device["type"] == "door_sensor"
        and device["status"] == "closed"
    )

    return {

        "system": "online",

        "rooms": len(rooms),

        "devices": len(devices),

        "devices_on": devices_on,

        "active_sensors": active_sensors,

        "closed_doors": closed_doors
    }


# ============================================================
# MANUAL DEVICE TOGGLE
# ============================================================

@app.post("/api/devices/{device_id}/toggle")
def toggle_device(device_id: int):

    for device in devices:

        if device["id"] == device_id:

            if device["status"] == "on":

                device["status"] = "off"

            else:

                device["status"] = "on"

            return device

    return {
        "error": "Device not found"
    }


# ============================================================
# RUN AUTOMATIONS
# ============================================================

def run_automations(sensor_id: int):

    actions = []

    # --------------------------------------------------------
    # Find the sensor
    # --------------------------------------------------------

    sensor = None

    for device in devices:

        if device["id"] == sensor_id:

            sensor = device

            break

    if sensor is None:

        return []


    # --------------------------------------------------------
    # Make sure this is a motion sensor
    # --------------------------------------------------------

    if sensor["type"] != "motion_sensor":

        return []


    # --------------------------------------------------------
    # Check automation rules
    # --------------------------------------------------------

    for rule in automation_rules:

        # Automation disabled
        if not rule["enabled"]:

            continue


        # This rule is not for motion sensors
        if rule["trigger"]["type"] != "motion_sensor":

            continue


        # ----------------------------------------------------
        # Find lights in the SAME ROOM as the sensor
        # ----------------------------------------------------

        for device in devices:

            if (
                device["room"] == sensor["room"]
                and device["type"] == "light"
            ):

                # Turn light ON
                device["status"] = "on"


                # User-friendly message
                action_message = (
                    f"{device['name']} turned on"
                )

                actions.append(action_message)


                # Save history
                automation_history.append({

                    "sensor_id": sensor_id,

                    "device_id": device["id"],

                    "action": action_message
                })


    return actions

async def automatic_motion_clear(sensor_id: int):

    try:
        # Wait until the sensor has been inactive
        # for the required amount of time
        await asyncio.sleep(MOTION_TIMEOUT)

        sensor = None

        # Find the sensor
        for device in devices:
            if device["id"] == sensor_id:
                sensor = device
                break

        if sensor is None:
            return

        # If the sensor is still active, nobody has
        # triggered a new motion event yet.
        if sensor["status"] != "active":
            return

        # Motion timeout reached
        sensor["status"] = "inactive"
        # Check whether motion lighting automation is enabled
        if not any(
                rule["enabled"]
                and rule["trigger"]["type"] == "motion_sensor"
                for rule in automation_rules
        ):
            return


        # Turn off lights in the same room
        for device in devices:

            if (
                device["room"] == sensor["room"]
                and device["type"] == "light"
                and device["status"] == "on"
            ):

                device["status"] = "off"

                action_message = (
                    f"{device['name']} turned off automatically"
                )

                automation_history.append({
                    "sensor_id": sensor_id,
                    "device_id": device["id"],
                    "action": action_message
                })

    except asyncio.CancelledError:

        return

    finally:
        # Remove only the task that is currently finishing.
        # Prevent cancelled tasks from deleting newer timers.
        if motion_tasks.get(sensor_id) is asyncio.current_task():
            motion_tasks.pop(sensor_id, None)

# ============================================================
# TRIGGER MOTION SENSOR
# ============================================================

@app.post("/api/sensors/{sensor_id}/trigger")
async def trigger_sensor(sensor_id: int):

    # Find the sensor
    sensor = None

    for device in devices:

        if device["id"] == sensor_id:
            sensor = device
            break

    # Sensor not found
    if sensor is None:
        return {
            "error": "Sensor not found"
        }

    # Make sure it is a motion sensor
    if sensor["type"] != "motion_sensor":
        return {
            "error": "This device is not a motion sensor"
        }

    # Cancel the previous timer for this sensor
    if sensor_id in motion_tasks:

        motion_tasks[sensor_id].cancel()

        del motion_tasks[sensor_id]

    # Mark motion sensor as active
    sensor["status"] = "active"

    # Run automation
    actions = run_automations(sensor_id)

    # Start a new inactivity timer
    motion_tasks[sensor_id] = asyncio.create_task(
        automatic_motion_clear(sensor_id)
    )

    return {
        "message": "Motion detected",
        "sensor": sensor,
        "actions": actions
    }
def run_door_security(door_id: int):

    actions = []

    door = None

    # Find the door sensor
    for device in devices:

        if device["id"] == door_id:
            door = device
            break

    if door is None:
        return []

    # Make sure it is a door sensor
    if door["type"] != "door_sensor":
        return []

    # Check security automation
    for rule in automation_rules:

        if not rule["enabled"]:
            continue

        if rule["trigger"]["type"] != "door_sensor":
            continue

        if rule["trigger"]["event"] != "opened":
            continue

        # Create security alert
        action_message = (
            f"Security alert: {door['name']} was opened"
        )

        actions.append(action_message)

        automation_history.append({
            "sensor_id": door_id,
            "device_id": door_id,
            "action": action_message
        })

    return actions
@app.post("/api/hardware/door-event")
def hardware_door_event(door_id: int, state: str):

    # Find the door
    door = None

    for device in devices:

        if device["id"] == door_id:
            door = device
            break

    # Door not found
    if door is None:
        return {
            "error": "Door sensor not found"
        }

    # Make sure it is a door sensor
    if door["type"] != "door_sensor":
        return {
            "error": "This device is not a door sensor"
        }


    # ========================================================
    # DOOR OPENED
    # ========================================================

    if state == "open":

        door["status"] = "open"

        actions = run_door_security(door_id)

        return {
            "message": "Door opened",
            "door": door,
            "actions": actions
        }


    # ========================================================
    # DOOR CLOSED
    # ========================================================

    elif state == "closed":

        door["status"] = "closed"

        return {
            "message": "Door closed",
            "door": door,
            "actions": []
        }


    # ========================================================
    # INVALID STATE
    # ========================================================

    else:

        return {
            "error": "Invalid door state. Use 'open' or 'closed'."
        }

@app.post("/api/hardware/sensor-event")
def hardware_sensor_event(sensor_id: int, state: str):

    # Find the sensor
    sensor = None

    for device in devices:
        if device["id"] == sensor_id:
            sensor = device
            break

    # Sensor not found
    if sensor is None:
        return {
            "error": "Sensor not found"
        }

    # Make sure it is a motion sensor
    if sensor["type"] != "motion_sensor":
        return {
            "error": "This device is not a motion sensor"
        }

    # -----------------------------
    # MOTION DETECTED
    # -----------------------------
    if state == "detected":

        sensor["status"] = "active"

        actions = run_automations(sensor_id)

        return {
            "message": "Motion detected",
            "sensor": sensor,
            "actions": actions
        }

    # -----------------------------
    # NO MOTION
    # -----------------------------
    elif state == "clear":

        sensor["status"] = "inactive"

        return {
            "message": "No motion detected",
            "sensor": sensor,
            "actions": []
        }


    # -----------------------------
    # INVALID STATE
    # -----------------------------
    else:

        return {
            "error": "Invalid sensor state. Use 'detected' or 'clear'."
        }

@app.post("/api/hardware/smoke-event")
def hardware_smoke_event(
    sensor_id: int,
    state: str
    ):

        # Find the smoke sensor
        sensor = None

        for device in devices:
            if device["id"] == sensor_id:
                sensor = device
                break

        # Sensor not found
        if sensor is None:
            return {
                "error": "Smoke sensor not found"
            }

        # Make sure it is actually a smoke sensor
        if sensor["type"] != "smoke_sensor":
            return {
                "error": "This device is not a smoke sensor"
            }

        # Update sensor state
        sensor["status"] = state

        actions = []

        # Only react when smoke is detected
        if state == "detected":

            for rule in automation_rules:

                if not rule["enabled"]:
                    continue

                if rule["trigger"]["type"] != "smoke_sensor":
                    continue

                if rule["trigger"].get("event") != "detected":
                    continue

                # User-friendly message
                action_message = (
                    f"Smoke detected in {sensor['room']}"
                )

                actions.append(action_message)

                # Save to history
                automation_history.append({
                    "action": action_message
                })

        return {
            "message": "Smoke event processed",
            "sensor": sensor,
            "actions": actions
        }
# ============================================================
# CLEAR MOTION SENSOR
# ============================================================

@app.post("/api/sensors/{sensor_id}/clear")
async def clear_sensor(sensor_id: int):

    # Find the requested sensor
    sensor = next(
        (device for device in devices if device["id"] == sensor_id),
        None
    )

    if sensor is None:
        return {"error": "Sensor not found"}

    if sensor["type"] != "motion_sensor":
        return {"error": "This device is not a motion sensor"}

    # Safely cancel the automatic timer
    task = motion_tasks.pop(sensor_id, None)

    if task is not None:
        task.cancel()

    # Reset the sensor
    was_active = sensor["status"] == "active"
    sensor["status"] = "inactive"

    actions = []

    # Check whether motion lighting automation is enabled
    automation_enabled = any(
        rule["enabled"]
        and rule["trigger"]["type"] == "motion_sensor"
        for rule in automation_rules
    )

    # Only switch off lights after an active motion event
    if was_active and automation_enabled:

        for device in devices:

            if (
                device["room"] == sensor["room"]
                and device["type"] == "light"
                and device["status"] == "on"
            ):

                device["status"] = "off"

                action_message = (
                    f"{device['name']} turned off automatically"
                )

                actions.append(action_message)

                automation_history.append({
                    "sensor_id": sensor_id,
                    "device_id": device["id"],
                    "action": action_message
                })

    return {
        "message": "No motion detected",
        "sensor": sensor,
        "actions": actions
    }