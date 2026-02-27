# utils.py
from pathlib import Path

from commands import ReqType, WriteCmd, ReadCmd, B2wValues


def read_cfg(dev, reg: B2wValues, verbose=False) -> bytes:
    cmd_data = ReadCmd.B2.value
    status = dev.ctrl_transfer(
        bmRequestType=ReqType.READ.value,
        bRequest=cmd_data["req"],
        wValue=reg.value,
        wIndex=0,
        data_or_wLength=4,
    )
    data = status.tobytes()
    if verbose:
        print(
            f"{cmd_data['req']:04x}::{reg.value:04x} Response: {status} ({data.hex(' ').upper()})"
        )
    return data


def write_data(dev, cmd: WriteCmd, data: bytes, verbose=False) -> int:
    cmd_data = cmd.value
    status = dev.ctrl_transfer(
        bmRequestType=ReqType.WRITE.value,
        bRequest=cmd_data["req"],
        wValue=cmd_data["wVal"],
        wIndex=0,
        data_or_wLength=data,
    )
    if verbose:
        print(
            f"{cmd_data['req']:04x}::{cmd_data['wVal']:04x} Data length written: {status}"
        )
    if not len(data) == status:
        print(
            f"{cmd_data['req']:04x}::{cmd_data['wVal']:04x} ERROR!!! DATA length: {len(data)} != RESPONSE: {status}"
        )
    return status


def write_cfg(dev, data: bytes, verbose=False) -> int:
    return write_data(dev, WriteCmd.B1, data, verbose)


def write_fw(dev, data: bytes, verbose=False) -> int:
    return write_data(dev, WriteCmd.FW, data, verbose)


def upload_firmware(dev, verbose=False) -> None:
    FIRMWARE = Path().cwd() / "data" / "u1902.bin"
    CHUNK_SIZE = 4096

    print("=====================")
    print("FIRMWARE UPLOAD START")
    print("=====================")
    i = 0
    total_bytes = 0
    with open(FIRMWARE, "rb") as f:
        while True:
            chunk = f.read(CHUNK_SIZE)
            total_bytes += len(chunk)
            if not chunk:
                break
            # Vendor OUT control transfer (from dump: 0x40 a4, value=1, index=0)
            status = write_fw(dev, chunk, verbose)
            if verbose:
                print(f"{i + 1}) len: {len(chunk)} status: {status}")
            i += 1
    print(f"Total bytes: {total_bytes} ({total_bytes / 1024} kB)")
    print("========================")
    print("FIRMWARE UPLOAD FINISHED")
    print("========================")
    print()
