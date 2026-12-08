import ctypes
import pytest

from conftest import (
    IDLE, READY, RUNNING, FAULT, EMERGENCY_STOP,
    OVERLOAD, LOW_BATTERY, INVALID_SENSOR,
    COMMUNICATION_TIMEOUT, ESTOP_ACTIVE,
)


@pytest.mark.parametrize(
    "field",
    ["load_kg", "battery_voltage"],
)
@pytest.mark.parametrize(
    "value",
    [float("nan"), float("inf"), float("-inf")],
)
def test_nonfinite_sensor_values(
    firmware, controller, valid_input, field, value
):
    setattr(valid_input, field, value)

    firmware.controller_update(
        ctypes.byref(controller), valid_input
    )

    assert controller.state == FAULT
    assert controller.fault == INVALID_SENSOR
    assert controller.movement_enabled == 0


@pytest.mark.parametrize(
    "field, value, expected_state, expected_fault",
    [
        ("load_kg", 3000.0, FAULT, OVERLOAD),
        ("battery_voltage", 15.0, FAULT, LOW_BATTERY),
        ("communication_age_ms", 5000,
         FAULT, COMMUNICATION_TIMEOUT),
        ("emergency_stop", 1,
         EMERGENCY_STOP, ESTOP_ACTIVE),
        ("load_kg", float("nan"),
         FAULT, INVALID_SENSOR),
    ],
)
def test_fault_injection_during_operation(
    firmware, controller, valid_input,
    field, value, expected_state, expected_fault
):
    ref = ctypes.byref(controller)

    firmware.controller_update(ref, valid_input)
    assert firmware.controller_start(ref) == 1

    assert controller.state == RUNNING
    assert controller.movement_enabled == 1

    setattr(valid_input, field, value)

    firmware.controller_update(ref, valid_input)

    assert controller.state == expected_state
    assert controller.fault == expected_fault
    assert controller.movement_enabled == 0

    assert firmware.controller_start(ref) == 0
    assert firmware.controller_reset(ref, valid_input) == 0


@pytest.mark.parametrize(
    "state",
    [IDLE, READY, RUNNING],
)
def test_reset_rejected_in_normal_states(
    firmware, controller, valid_input, state
):
    ref = ctypes.byref(controller)

    if state in (READY, RUNNING):
        firmware.controller_update(ref, valid_input)

    if state == RUNNING:
        assert firmware.controller_start(ref) == 1

    assert controller.state == state

    previous_movement = controller.movement_enabled

    assert firmware.controller_reset(ref, valid_input) == 0

    assert controller.state == state
    assert controller.movement_enabled == previous_movement
