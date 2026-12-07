
#include "controller.h"
#include <math.h>

static FaultCode validate_input(SensorInput input)
{
    if (input.emergency_stop != 0) {
        return ESTOP_ACTIVE;
    }

    if (!isfinite(input.load_kg) ||
        !isfinite(input.battery_voltage) ||
        input.load_kg < 0 ||
        input.battery_voltage < 0 ||
        input.battery_voltage > MAX_BATTERY_V ||
        input.communication_age_ms < 0) {
        return INVALID_SENSOR;
    }

    if (input.load_kg > MAX_LOAD_KG) {
        return OVERLOAD;
    }

    if (input.battery_voltage < MIN_BATTERY_V) {
        return LOW_BATTERY;
    }

    if (input.communication_age_ms >= COMM_TIMEOUT_MS) {
        return COMMUNICATION_TIMEOUT;
    }

    return NO_FAULT;
}

void controller_init(Controller *controller)
{
    controller->state = IDLE;
    controller->fault = NO_FAULT;
    controller->movement_enabled = 0;
}

void controller_update(
    Controller *controller,
    SensorInput input
)
{
    FaultCode fault = validate_input(input);

    if (fault == ESTOP_ACTIVE) {
        controller->state = EMERGENCY_STOP;
        controller->fault = ESTOP_ACTIVE;
        controller->movement_enabled = 0;
        return;
    }

    if (controller->state == FAULT ||
        controller->state == EMERGENCY_STOP) {
        controller->movement_enabled = 0;
        return;
    }

    if (fault != NO_FAULT) {
        controller->state = FAULT;
        controller->fault = fault;
        controller->movement_enabled = 0;
        return;
    }

    if (controller->state == IDLE) {
        controller->state = READY;
    }

    controller->fault = NO_FAULT;

    controller->movement_enabled =
        (controller->state == RUNNING);
}

int controller_start(Controller *controller)
{
    if (controller->state != READY) {
        return 0;
    }

    controller->state = RUNNING;
    controller->movement_enabled = 1;

    return 1;
}

int controller_stop(Controller *controller)
{
    if (controller->state != RUNNING) {
        return 0;
    }

    controller->state = READY;
    controller->movement_enabled = 0;

    return 1;
}

int controller_reset(
    Controller *controller,
    SensorInput input
)
{
    if (controller->state != FAULT &&
        controller->state != EMERGENCY_STOP) {
        return 0;
    }

    if (validate_input(input) != NO_FAULT) {
        return 0;
    }

    controller_init(controller);

    return 1;
}
