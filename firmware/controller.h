
#ifndef CONTROLLER_H
#define CONTROLLER_H

#define MAX_LOAD_KG 2000.0
#define MIN_BATTERY_V 20.0
#define MAX_BATTERY_V 30.0
#define COMM_TIMEOUT_MS 1000

typedef enum {
    IDLE = 0,
    READY,
    RUNNING,
    FAULT,
    EMERGENCY_STOP
} ControllerState;

typedef enum {
    NO_FAULT = 0,
    OVERLOAD,
    LOW_BATTERY,
    INVALID_SENSOR,
    COMMUNICATION_TIMEOUT,
    ESTOP_ACTIVE
} FaultCode;

typedef struct {
    double load_kg;
    double battery_voltage;
    int emergency_stop;
    int communication_age_ms;
} SensorInput;

typedef struct {
    ControllerState state;
    FaultCode fault;
    int movement_enabled;
} Controller;

void controller_init(Controller *controller);

void controller_update(
    Controller *controller,
    SensorInput input
);

int controller_start(Controller *controller);

int controller_stop(Controller *controller);

int controller_reset(
    Controller *controller,
    SensorInput input
);

#endif
