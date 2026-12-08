import ctypes
import pytest

from conftest import (
    IDLE, READY, RUNNING, FAULT, EMERGENCY_STOP,
    NO_FAULT, OVERLOAD, ESTOP_ACTIVE,
)


def test_exact_load_limit_accepted(
    firmware, controller, valid_input
):
    valid_input.load_kg = 2000.0
    firmware.controller_update(
        ctypes.byref(controller), valid_input
    )

    assert controller.state == READY
    assert controller.fault == NO_FAULT


def test_emergency_stop_priority(
    firmware, controller, valid_input
):
    valid_input.load_kg = 3000.0
    valid_input.battery_voltage = 10.0
    valid_input.communication_age_ms = 5000
    valid_input.emergency_stop = 1

    firmware.controller_update(
        ctypes.byref(controller), valid_input
    )

    assert controller.state == EMERGENCY_STOP
    assert controller.fault == ESTOP_ACTIVE
    assert controller.movement_enabled == 0


def test_fault_remains_latched(
    firmware, controller, valid_input
):
    ref = ctypes.byref(controller)

    valid_input.load_kg = 3000.0
    firmware.controller_update(ref, valid_input)

    assert controller.state == FAULT
    assert controller.fault == OVERLOAD

    valid_input.load_kg = 1000.0

    for _ in range(10):
        firmware.controller_update(ref, valid_input)
        assert controller.state == FAULT
        assert controller.movement_enabled == 0


def test_no_automatic_restart_after_reset(
    firmware, controller, valid_input
):
    ref = ctypes.byref(controller)

    valid_input.emergency_stop = 1
    firmware.controller_update(ref, valid_input)

    valid_input.emergency_stop = 0

    assert firmware.controller_reset(ref, valid_input) == 1
    assert controller.state == IDLE
    assert controller.movement_enabled == 0

    firmware.controller_update(ref, valid_input)

    assert controller.state == READY
    assert controller.movement_enabled == 0


@pytest.mark.parametrize("state", [IDLE, READY])
def test_invalid_stop_rejected(
    firmware, controller, valid_input, state
):
    ref = ctypes.byref(controller)

    if state == READY:
        firmware.controller_update(ref, valid_input)

    assert firmware.controller_stop(ref) == 0
    assert controller.state == state
    assert controller.movement_enabled == 0


def test_duplicate_start_rejected(
    firmware, controller, valid_input
):
    ref = ctypes.byref(controller)

    firmware.controller_update(ref, valid_input)

    assert firmware.controller_start(ref) == 1
    assert firmware.controller_start(ref) == 0
    assert controller.state == RUNNING
    assert controller.movement_enabled == 1


def test_emergency_stop_overrides_existing_fault(
    firmware, controller, valid_input
):
    ref = ctypes.byref(controller)

    valid_input.load_kg = 3000.0
    firmware.controller_update(ref, valid_input)
    assert controller.state == FAULT

    valid_input.emergency_stop = 1
    firmware.controller_update(ref, valid_input)

    assert controller.state == EMERGENCY_STOP
    assert controller.fault == ESTOP_ACTIVE
    assert controller.movement_enabled == 0
