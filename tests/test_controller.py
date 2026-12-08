import ctypes
import pytest

from conftest import (
    IDLE, READY, RUNNING, FAULT, EMERGENCY_STOP,
    NO_FAULT, OVERLOAD, LOW_BATTERY, INVALID_SENSOR,
    COMMUNICATION_TIMEOUT, ESTOP_ACTIVE,
)


def test_initialization(controller):
    assert controller.state == IDLE
    assert controller.fault == NO_FAULT
    assert controller.movement_enabled == 0


def test_valid_input(firmware, controller, valid_input):
    firmware.controller_update(ctypes.byref(controller), valid_input)
    assert controller.state == READY
    assert controller.fault == NO_FAULT
    assert controller.movement_enabled == 0


def test_start_from_ready(firmware, controller, valid_input):
    firmware.controller_update(ctypes.byref(controller), valid_input)
    assert firmware.controller_start(ctypes.byref(controller)) == 1
    assert controller.state == RUNNING
    assert controller.movement_enabled == 1


def test_start_from_idle_rejected(firmware, controller):
    assert firmware.controller_start(ctypes.byref(controller)) == 0
    assert controller.state == IDLE
    assert controller.movement_enabled == 0


def test_normal_stop(firmware, controller, valid_input):
    firmware.controller_update(ctypes.byref(controller), valid_input)
    firmware.controller_start(ctypes.byref(controller))
    assert firmware.controller_stop(ctypes.byref(controller)) == 1
    assert controller.state == READY
    assert controller.movement_enabled == 0


def test_emergency_stop(firmware, controller, valid_input):
    valid_input.emergency_stop = 1
    firmware.controller_update(ctypes.byref(controller), valid_input)
    assert controller.state == EMERGENCY_STOP
    assert controller.fault == ESTOP_ACTIVE
    assert controller.movement_enabled == 0


@pytest.mark.parametrize(
    "load, expected_state, expected_fault",
    [
        (0.0, READY, NO_FAULT),
        (1999.0, READY, NO_FAULT),
        (2000.0, READY, NO_FAULT),
        (2001.0, FAULT, OVERLOAD),
        (-1.0, FAULT, INVALID_SENSOR),
    ],
)
def test_load_boundaries(
    firmware, controller, valid_input,
    load, expected_state, expected_fault
):
    valid_input.load_kg = load
    firmware.controller_update(ctypes.byref(controller), valid_input)
    assert controller.state == expected_state
    assert controller.fault == expected_fault
    assert controller.movement_enabled == 0


@pytest.mark.parametrize(
    "voltage, expected_state, expected_fault",
    [
        (19.9, FAULT, LOW_BATTERY),
        (20.0, READY, NO_FAULT),
        (20.1, READY, NO_FAULT),
        (29.9, READY, NO_FAULT),
        (30.0, READY, NO_FAULT),
        (30.1, FAULT, INVALID_SENSOR),
        (-1.0, FAULT, INVALID_SENSOR),
    ],
)
def test_battery_boundaries(
    firmware, controller, valid_input,
    voltage, expected_state, expected_fault
):
    valid_input.battery_voltage = voltage
    firmware.controller_update(ctypes.byref(controller), valid_input)
    assert controller.state == expected_state
    assert controller.fault == expected_fault
    assert controller.movement_enabled == 0


@pytest.mark.parametrize(
    "age, expected_state, expected_fault",
    [
        (0, READY, NO_FAULT),
        (999, READY, NO_FAULT),
        (1000, FAULT, COMMUNICATION_TIMEOUT),
        (1001, FAULT, COMMUNICATION_TIMEOUT),
        (-1, FAULT, INVALID_SENSOR),
    ],
)
def test_communication_boundaries(
    firmware, controller, valid_input,
    age, expected_state, expected_fault
):
    valid_input.communication_age_ms = age
    firmware.controller_update(ctypes.byref(controller), valid_input)
    assert controller.state == expected_state
    assert controller.fault == expected_fault
    assert controller.movement_enabled == 0
