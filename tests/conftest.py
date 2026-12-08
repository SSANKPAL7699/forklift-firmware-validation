import ctypes
import platform
from pathlib import Path

import pytest

IDLE = 0
READY = 1
RUNNING = 2
FAULT = 3
EMERGENCY_STOP = 4

NO_FAULT = 0
OVERLOAD = 1
LOW_BATTERY = 2
INVALID_SENSOR = 3
COMMUNICATION_TIMEOUT = 4
ESTOP_ACTIVE = 5


class SensorInput(ctypes.Structure):
    _fields_ = [
        ("load_kg", ctypes.c_double),
        ("battery_voltage", ctypes.c_double),
        ("emergency_stop", ctypes.c_int),
        ("communication_age_ms", ctypes.c_int),
    ]


class Controller(ctypes.Structure):
    _fields_ = [
        ("state", ctypes.c_int),
        ("fault", ctypes.c_int),
        ("movement_enabled", ctypes.c_int),
    ]


@pytest.fixture(scope="session")
def firmware():
    root = Path(__file__).resolve().parents[1]
    extension = "dylib" if platform.system() == "Darwin" else "so"
    library_path = root / "build" / f"libcontroller.{extension}"

    if not library_path.exists():
        pytest.fail("Firmware library not found. Run make first.")

    lib = ctypes.CDLL(str(library_path))

    lib.controller_init.argtypes = [ctypes.POINTER(Controller)]
    lib.controller_init.restype = None

    lib.controller_update.argtypes = [
        ctypes.POINTER(Controller), SensorInput
    ]
    lib.controller_update.restype = None

    lib.controller_start.argtypes = [ctypes.POINTER(Controller)]
    lib.controller_start.restype = ctypes.c_int

    lib.controller_stop.argtypes = [ctypes.POINTER(Controller)]
    lib.controller_stop.restype = ctypes.c_int

    lib.controller_reset.argtypes = [
        ctypes.POINTER(Controller), SensorInput
    ]
    lib.controller_reset.restype = ctypes.c_int

    return lib


@pytest.fixture
def controller(firmware):
    instance = Controller()
    firmware.controller_init(ctypes.byref(instance))
    return instance


@pytest.fixture
def valid_input():
    return SensorInput(1000.0, 24.0, 0, 100)
