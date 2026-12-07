
# Forklift Controller Firmware Requirements

## 1. Project Overview

This project implements a simulated forklift controller
in C with a Python-based automated validation framework.

The project demonstrates requirements-based testing,
state-machine validation, integration testing, regression
testing, boundary value analysis, and fault injection.

This is an educational simulation and is not intended
for deployment on physical industrial equipment.

## 2. Functional Requirements

| ID | Requirement |
|---|---|
| REQ-001 | Controller shall initialize in IDLE state. |
| REQ-002 | Controller shall enter READY when inputs are valid. |
| REQ-003 | Controller shall enter RUNNING only from READY following a start request. |
| REQ-004 | Emergency stop shall override all other operating conditions. |
| REQ-005 | Controller shall enter FAULT when load exceeds the simulated limit. |
| REQ-006 | Controller shall enter FAULT when battery voltage is below the simulated minimum. |
| REQ-007 | Controller shall enter FAULT when sensor inputs are invalid. |
| REQ-008 | Controller shall enter FAULT when communication times out. |
| REQ-009 | Controller shall reject invalid state transitions. |
| REQ-010 | Controller shall return to IDLE after an explicit reset when fault conditions are cleared. |
| REQ-011 | Simulated movement shall be disabled in IDLE, READY, FAULT and EMERGENCY_STOP. |
| REQ-012 | Controller shall provide diagnostic fault codes. |
| REQ-013 | A normal stop request shall transition RUNNING to READY. |
| REQ-014 | FAULT and EMERGENCY_STOP shall remain latched until a valid reset. |

## 3. Simulation Parameters

- Maximum load: 2000 kg
- Minimum battery voltage: 20 V
- Maximum battery voltage: 30 V
- Communication timeout: 1000 ms
- Negative load readings: invalid
- Non-finite sensor readings: invalid

All thresholds are synthetic test parameters, not
manufacturer specifications or certified safety limits.

## 4. Validation Scope

- Functional testing
- Integration testing
- Regression testing
- Boundary value analysis
- Negative testing
- Fault injection
- State transition testing
- Recovery testing
- Diagnostic code validation

## 5. Acceptance Criteria

- All defined requirements must have associated tests.
- All automated tests must pass before release.
- Invalid inputs must produce expected diagnostic results.
- Simulated movement must be disabled during fault states.
- Test results must be reproducible.
- Test execution results must be documented.
