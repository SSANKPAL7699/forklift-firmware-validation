import ctypes
import pytest

from conftest import (
    IDLE, READY, RUNNING, FAULT, EMERGENCY_STOP,
    NO_FAULT, OVERLOAD, LOW_BATTERY,
    COMMUNICATION_TIMEOUT, ESTOP_ACTIVE,
)


def test_complete_operating_cycle(
    firmware, controller, valid_input
):
    ref = ctypes.byref(controller)

    assert controller.state == IDLE

    firmware.controller_update(ref, valid_input)
    assert controller.state == READY

    assert firmware.controller_start(ref) == 1
    assert controller.state == RUNNING
    assert controller.movement_enabled == 1

    firmware.controller_update(ref, valid_input)
    assert controller.state == RUNNING

    assert firmware.controller_stop(ref) == 1
    assert controller.state == READY
    assert controller.movement_enabled == 0


@pytest.mark.parametrize(
    "field, value, expected_fault",
    [
        ("load_kg", 2500.0, OVERLOAD),
        ("battery_voltage", 18.0, LOW_BATTERY),
        ("communication_age_ms", 1500,
         COMMUNICATION_TIMEOUT),
    ],
)
def test_running_fault_recovery(
    firmware, controller, valid_input,
    field, value, expected_fault
):
    ref = ctypes.byref(controller)

    firmware.controller_update(ref, valid_input)
    firmware.controller_start(ref)

    original_value = getattr(valid_input, field)
    setattr(valid_input, field, value)

    firmware.controller_update(ref, valid_input)

    assert controller.state == FAULT
    assert controller.fault == expected_fault
    assert controller.movement_enabled == 0

    assert firmware.controller_start(ref) == 0
    assert firmware.controller_reset(ref, valid_input) == 0

    setattr(valid_input, field, original_value)

    firmware.controller_update(ref, valid_input)
    assert controller.state == FAULT

    assert firmware.controller_reset(ref, valid_input) == 1
    assert controller.state == IDLE
    assert controller.fault == NO_FAULT
    assert controller.movement_enabled == 0

    firmware.controller_update(ref, valid_input)
    assert controller.state == READY

    assert firmware.controller_start(ref) == 1
    assert controller.state == RUNNING


def test_emergency_stop_recovery(
    firmware, controller, valid_input
):
    ref = ctypes.byref(controller)

    firmware.controller_update(ref, valid_input)
    firmware.controller_start(ref)

    valid_input.emergency_stop = 1
    firmware.controller_update(ref, valid_input)

    assert controller.state == EMERGENCY_STOP
    assert controller.fault == ESTOP_ACTIVE
    assert controller.movement_enabled == 0

    assert firmware.controller_reset(ref, valid_input) == 0

    valid_input.emergency_stop = 0
    firmware.controller_update(ref, valid_input)

    assert controller.state == EMERGENCY_STOP

    assert firmware.controller_reset(ref, valid_input) == 1
    assert controller.state == IDLE
    assert controller.movement_enabled == 0


def test_repeated_operating_cycles(
    firmware, controller, valid_input
):
    ref = ctypes.byref(controller)

    for _ in range(100):
        firmware.controller_update(ref, valid_input)
        assert controller.state == READY

        assert firmware.controller_start(ref) == 1
        assert controller.state == RUNNING

        assert firmware.controller_stop(ref) == 1
        assert controller.state == READY
        assert controller.movement_enabled == 0
