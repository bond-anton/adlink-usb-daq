# initialization.py
import usb.core
import usb.util
import sys

from commands import ReqType, WriteCmd, ReadCmd, B2wValues
from utils import read_cfg, write_cfg, upload_firmware


# VID/PID from dump
VID = 0x0B63
PID = 0x8053

# Find the device
dev = usb.core.find(idVendor=VID, idProduct=PID)
if dev is None:
    sys.exit("Device not found")

# Detach from kernel if attached (e.g., if another driver claimed it)
if dev.is_kernel_driver_active(0):
    dev.detach_kernel_driver(0)

# Set configuration 1 (from dump)
dev.set_configuration()

# Claim interface 0
cfg = dev.get_active_configuration()
intf = cfg[(0, 0)]
usb.util.claim_interface(dev, intf)

upload_firmware(dev)

# Post-load configuration (replicate dump's 0xb1 writes and 0xb2 reads)

# Read CFG first
status = read_cfg(dev, B2wValues._DF04)
print(f"DF04 status: {status.hex(' ').upper()}")
status = read_cfg(dev, B2wValues._DF00)
print(f"DF00 status: {status.hex(' ').upper()}")
status = read_cfg(dev, B2wValues._D9F4)
print(f"D9F4 status: {status.hex(' ').upper()}")
status = read_cfg(dev, B2wValues._3FD0)
print(f"3FD0 status: {status.hex(' ').upper()}")


status = write_cfg(dev, bytearray([0x50, 0xD8, 0x00, 0x51, 0xD8, 0x00]))
status = write_cfg(dev, bytearray([0x50, 0xD8, 0x00, 0x51, 0xD8, 0x01]))
status = write_cfg(dev, bytearray([0x50, 0xD8, 0x02, 0x51, 0xD8, 0x00]))
status = write_cfg(dev, bytearray([0x50, 0xD8, 0x02, 0x51, 0xD8, 0x01]))

status = read_cfg(dev, B2wValues._3FA0)
print(f"3FA0 status: {status.hex(' ').upper()}")

status = write_cfg(
    dev,
    bytearray([0x20, 0xD9, 0x00, 0x21, 0xD9, 0x00, 0x22, 0xD9, 0x00, 0x23, 0xD9, 0x00]),
)
status = write_cfg(
    dev,
    bytearray([0x24, 0xD9, 0x01, 0x25, 0xD9, 0x00, 0x26, 0xD9, 0x06, 0x27, 0xD9, 0x00]),
)
status = write_cfg(
    dev,
    bytearray([0x30, 0xD9, 0xAF, 0x31, 0xD9, 0x01, 0x32, 0xD9, 0x83, 0x33, 0xD9, 0x01]),
)
status = write_cfg(
    dev,
    bytearray([0x34, 0xD9, 0x7D, 0x35, 0xD9, 0x01, 0x36, 0xD9, 0x89, 0x37, 0xD9, 0x01]),
)
status = write_cfg(
    dev,
    bytearray([0x60, 0xD9, 0xFC, 0x61, 0xD9, 0xFF, 0x62, 0xD9, 0xFD, 0x63, 0xD9, 0xFF]),
)
status = write_cfg(
    dev,
    bytearray([0x64, 0xD9, 0x5E, 0x65, 0xD9, 0xFE, 0x66, 0xD9, 0x5E, 0x67, 0xD9, 0xFE]),
)


status = read_cfg(dev, B2wValues._D8D4)
print(f"D8D4 status: {status.hex(' ').upper()}")
status = read_cfg(dev, B2wValues._D8D8)
print(f"D8D8 status: {status.hex(' ').upper()}")
status = read_cfg(dev, B2wValues._D8D8)
print(f"D8D8 status: {status.hex(' ').upper()}")

status = write_cfg(
    dev,
    bytearray([0xD8, 0xD8, 0xFF, 0xD9, 0xD8, 0xFF, 0xDA, 0xD8, 0x00, 0xDB, 0xD8, 0x00]),
)
status = read_cfg(dev, B2wValues._D8D8)
print(f"D8D8 status: {status.hex(' ').upper()}")


# Add more as needed...

# Release interface
usb.util.release_interface(dev, intf)
usb.util.dispose_resources(dev)

print("Device initialized")
