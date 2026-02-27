# USB-DAQ

`usb-daq` is pure Python driver for Adlink USB-DAQ devices.

## Purpose

The driver is needed because official `ud-dask` driver supports only limited
number of Linux distributions and kernel versions.

## Supported / Tested boards

The only board, which is being tested is `USB-1902`, the one I have.
However it should not be hard to extend the list of the boards.

## Features

The driver is at the very initial development stage.

### What is implemented:

- Firmware loading.

## Usage

To use the driver you need to clone the repository and copy official binary
firmware files the ones with `.bin` extension from `ud-dask` driver into `data` directory.
