# Forklift Firmware Validation & Test Automation

![C](https://img.shields.io/badge/C-Firmware-blue)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![pytest](https://img.shields.io/badge/pytest-51_tests-green)
![Tests](https://img.shields.io/badge/Tests-51_passed-green)
![Coverage](https://img.shields.io/badge/Line_Coverage-100%25-green)
![Branch Coverage](https://img.shields.io/badge/Branch_Coverage-100%25-green)

## Project Overview

A host-based forklift controller simulation and automated software
validation framework demonstrating firmware testing, requirements-based
validation, integration testing, regression testing and fault injection.

The controller is implemented in C and tested through a Python pytest
framework using ctypes.

## Key Achievements

| Metric | Verified Result |
|---|---:|
| Automated test cases | 51 |
| Local test pass rate | 100% |
| Function coverage | 100% (6/6) |
| Line coverage | 100% (81/81) |
| Branch coverage | 100% (40/40) |
| Region coverage | 94.94% (75/79) |
| Requirements mapped to tests | 14/14 |
| Repeated simulated operating cycles | 100 |
| Controlled defects detected | 1 |
| Tests detecting the seeded defect | 2 |

## System Architecture

```mermaid
flowchart TD
    A[Python pytest Test Suite] --> B[ctypes Interface]
    B --> C[C Controller Shared Library]
    C --> D[Sensor Input Validation]
    C --> E[Controller State Machine]
    C --> F[Fault Detection and Diagnostics]
    D --> G[Controller Outputs]
    E --> G
    F --> G
    A --> H[HTML and JUnit XML Reports]
    C --> I[LLVM Coverage Analysis]
```

## Controller Features

- Finite state machine implementation
- Load threshold validation
- Battery voltage monitoring
- Communication timeout detection
- Emergency-stop handling
- Invalid sensor detection
- Fault latching and diagnostic codes
- Explicit fault reset and recovery
- Movement enable and disable logic

## Controller States

```mermaid
stateDiagram-v2
    [*] --> IDLE
    IDLE --> READY: Valid inputs
    READY --> RUNNING: Start
    RUNNING --> READY: Stop
    IDLE --> FAULT: Invalid inputs
    READY --> FAULT: Fault detected
    RUNNING --> FAULT: Fault detected
    IDLE --> EMERGENCY_STOP: Emergency stop
    READY --> EMERGENCY_STOP: Emergency stop
    RUNNING --> EMERGENCY_STOP: Emergency stop
    FAULT --> EMERGENCY_STOP: Emergency stop
    FAULT --> IDLE: Valid reset
    EMERGENCY_STOP --> IDLE: Valid reset
```

## Testing Strategy

| Test Category | Test Cases |
|---|---:|
| Functional and boundary testing | 23 |
| Integration testing | 6 |
| Regression testing | 8 |
| Fault injection and negative testing | 14 |
| Total | 51 |

### Fault Injection Scenarios

- Overload conditions
- Low battery voltage
- Communication timeouts
- Emergency-stop activation
- NaN and infinite sensor readings
- Invalid state transitions
- Invalid reset operations

## Mutation Testing

A controlled boundary comparison defect was introduced
to evaluate automated defect detection.

| Build | Passed | Failed |
|---|---:|---:|
| Original controller | 51 | 0 |
| Mutated controller | 49 | 2 |
| Restored controller | 51 | 0 |

Both boundary-value and regression tests detected the
seeded defect. The original controller was restored,
and all 51 tests passed during retesting.

## Technology Stack

| Technology | Purpose |
|---|---|
| C | Controller implementation |
| Python | Test automation |
| pytest | Automated validation |
| ctypes | Python-to-C integration |
| Clang | C compilation |
| LLVM | Source-based code coverage |
| Make | Build automation |
| Git | Version control |
| GitHub Actions | Continuous integration |
| HTML and JUnit XML | Test reporting |

## Repository Structure

```text
forklift-firmware-validation/
├── firmware/
│   ├── controller.c
│   └── controller.h
├── tests/
│   ├── conftest.py
│   ├── test_controller.py
│   ├── test_integration.py
│   ├── test_regression.py
│   └── test_fault_injection.py
├── docs/
│   ├── requirements.md
│   ├── test_plan.md
│   ├── traceability_matrix.md
│   └── defect_reports.md
├── reports/
├── .github/workflows/
│   └── firmware-validation.yml
├── Makefile
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.13
- Clang
- Make
- Git
- macOS or Linux

### Environment Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Build the Controller

```bash
make
```

### Execute Automated Tests

```bash
python -m pytest tests/ -v
```

### Generate Validation Reports

```bash
mkdir -p reports
python -m pytest tests/ -v \
  --html=reports/full_validation_report.html \
  --self-contained-html \
  --junitxml=reports/test_results.xml
```

## Continuous Integration

GitHub Actions is configured to build and test the
controller on Linux and macOS.

The workflow performs:

1. Repository checkout
2. Python environment setup
3. Dependency installation
4. C controller compilation
5. Automated test execution
6. HTML and JUnit XML report generation
7. Test artifact upload

Local macOS validation is complete.
Remote CI execution is pending verification.

## Engineering Documentation

- [Software Requirements](docs/requirements.md)
- [Software Validation Test Plan](docs/test_plan.md)
- [Requirements Traceability Matrix](docs/traceability_matrix.md)
- [Defect Report and Resolution](docs/defect_reports.md)

## Limitations

This is an independent educational software engineering
project using simulated sensor inputs and controller logic.

No physical forklift, production firmware or embedded
hardware was used. Controller thresholds are illustrative
and are not manufacturer specifications.

The project is not safety-certified or intended for
production deployment. Four source code regions remain
uncovered.

## Future Enhancements

- Hardware-in-the-loop testing
- Microcontroller integration
- CAN bus communication simulation
- Real-time performance validation
- Expanded mutation testing
- Automated coverage reporting in CI

## Author

**Shreya Sankpal**

M.S. Computer Science  
Binghamton University, SUNY — December 2026

[GitHub](https://github.com/SSANKPAL7699) |
[LinkedIn](https://linkedin.com/in/shreya-sankpal-b5501118b)