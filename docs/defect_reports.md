# Software Defect Report

## DEF-001: Incorrect Maximum Load Boundary Validation

### Defect Information

- Defect ID: DEF-001
- Reported date: December 7, 2026
- Component: Forklift Controller
- Source file: firmware/controller.c
- Category: Boundary Value Validation
- Assigned severity: Major (simulation)
- Status: Closed
- Related requirement: REQ-005
- Discovery method: Controlled mutation testing

## Description

A deliberately introduced comparison operator defect
caused the simulated controller to reject a valid load
of exactly 2000 kg.

This defect was seeded intentionally to evaluate
the effectiveness of the automated test suite.

## Preconditions

- Controller initialized
- Battery voltage within the valid range
- Emergency stop inactive
- Communication status valid

## Steps to Reproduce

1. Change the overload comparison operator from > to >=.
2. Compile the modified C controller using Make.
3. Execute the automated pytest test suite.
4. Observe the controller state at a load of 2000 kg.

## Expected Behavior

The controller should accept a load of exactly
2000 kg and transition to READY.

Expected controller state: READY (1).

## Actual Behavior

The modified controller incorrectly transitions
to FAULT (3).

Observed assertion failure: assert 3 == 1.

## Root Cause

An incorrect greater-than-or-equal comparison
was used instead of a strict greater-than comparison.

Defective comparison:

    input.load_kg >= MAX_LOAD_KG

Correct comparison:

    input.load_kg > MAX_LOAD_KG

## Affected Test Cases

| Test Case | Result |
|---|---|
| test_load_boundaries[2000.0-1-0] | FAIL |
| test_exact_load_limit_accepted | FAIL |

## Resolution

Restored the original controller source code,
rebuilt the shared library and reran all automated tests.

## Retest Results

| Metric | Baseline | Mutated | Restored |
|---|---|---|---|
| Total tests | 51 | 51 | 51 |
| Passed | 51 | 49 | 51 |
| Failed | 0 | 2 | 0 |
| Pass rate | 100% | 96.08% | 100% |

The restored test suite completed with 51 passed
in 0.15 seconds.

Git diff verification confirmed that no changes
remained in the controller source file.

## Conclusion

Both boundary-value and regression tests successfully
detected the intentionally introduced defect.

The original controller was restored and all
51 automated tests passed during retesting.

This experiment demonstrates automated defect
detection, root cause analysis and regression
validation within a host-based software simulation.

No naturally occurring production defect or
physical hardware failure is claimed.
