#!/usr/bin/env python3
"""
Python ctypes wrapper for ADLINK UD-DASK/X (USB DAQ driver)
Based on udask.h for USB-1902 and similar devices
"""

import ctypes
from ctypes import c_uint16 as U16
from ctypes import c_uint32 as U32
from ctypes import c_uint64 as U64
from ctypes import c_int16 as I16
from ctypes import c_int32 as I32
from ctypes import c_double as F64
from ctypes import c_void_p, c_char_p, POINTER, byref, CFUNCTYPE

# ───────────────────────────────────────────────
#  1. Load the shared library
#     Adjust path/name if needed
# ───────────────────────────────────────────────
try:
    # Most common names/locations — pick one or adjust
    lib = ctypes.CDLL("/usr/lib/libusb_dask64.so")  # option A
    # lib = ctypes.CDLL("libud-dask.so")                       # option B — if in LD_LIBRARY_PATH
    # lib = ctypes.CDLL("/usr/lib/x86_64-linux-gnu/libud-dask.so")
except OSError as e:
    print("Cannot load UD-DASK library:", e)
    print("Try: sudo ldconfig   or   export LD_LIBRARY_PATH=/path/to/dir")
    raise

# ───────────────────────────────────────────────
#  Error codes (from header)
# ───────────────────────────────────────────────
NoError = 0
# ... you can add more if needed


# ───────────────────────────────────────────────
#  Helper to check return value
# ───────────────────────────────────────────────
def check_error(code: int, func_name: str = ""):
    if code != NoError:
        msg = f"UD-DASK error {code} in {func_name}"
        # You can make a dict of error → string later
        raise RuntimeError(msg)
    return code


# ───────────────────────────────────────────────
#  Basic card handling
# ───────────────────────────────────────────────


def UD_Register_Card(CardType: int, card_num: int) -> int:
    """Returns card handle or negative error"""
    res = lib.UD_Register_Card(U16(CardType), U16(card_num))
    check_error(res, "UD_Register_Card")
    return res


def UD_Release_Card(CardNumber: int) -> int:
    res = lib.UD_Release_Card(U16(CardNumber))
    check_error(res, "UD_Release_Card")
    return res


# ───────────────────────────────────────────────
#  USB-1902 specific AI config
# ───────────────────────────────────────────────


def UD_AI_1902_Config(
    CardNumber: int,
    wConfigCtrl: int,
    wTrigCtrl: int,
    dwTrgLevel: int,
    wReTriggerCnt: int,
    dwDelayCount: int,
) -> int:
    res = lib.UD_AI_1902_Config(
        U16(CardNumber),
        U16(wConfigCtrl),
        U16(wTrigCtrl),
        U32(dwTrgLevel),
        U32(wReTriggerCnt),
        U32(dwDelayCount),
    )
    check_error(res, "UD_AI_1902_Config")
    return res


# ───────────────────────────────────────────────
#  Example: continuous analog input
# ───────────────────────────────────────────────


def UD_AI_ContReadMultiChannels(
    CardNumber: int,
    NumChans: int,
    Chans: list[int],  # list of channel numbers
    AdRanges: list[int],  # list of AD_B_xx constants
    Buffer: ctypes.Array,  # c_uint16 array or numpy
    ReadCount: int,
    SampleRate: float,
    SyncMode: int,
) -> int:
    # Convert lists to C arrays
    c_chans = (U16 * len(Chans))(*Chans)
    c_ranges = (U16 * len(AdRanges))(*AdRanges)

    res = lib.UD_AI_ContReadMultiChannels(
        U16(CardNumber),
        U16(NumChans),
        c_chans,
        c_ranges,
        Buffer,
        U32(ReadCount),
        F64(SampleRate),
        U16(SyncMode),
    )
    check_error(res, "UD_AI_ContReadMultiChannels")
    return res


# ───────────────────────────────────────────────
#  Quick usage example
# ───────────────────────────────────────────────
if __name__ == "__main__":
    try:
        # USB-1902 = 1
        card = UD_Register_Card(1, 0)  # first card
        print(f"Card registered: handle = {card}")

        # Example config (adjust values!)
        # wConfigCtrl = P1902_AI_SingEnded | P1902_AI_CONVSRC_INT
        # wTrigCtrl   = P1902_AI_TRGSRC_SOFT | P1902_AI_TrgPositive | P1902_AI_TRGMOD_POST
        UD_AI_1902_Config(card, 0x01, 0x030, 0, 0, 0)

        print("Configuration done")

        # ... add AI read, AO, DIO, etc.

    except Exception as e:
        print("Error:", e)
    finally:
        if "card" in locals():
            UD_Release_Card(card)
