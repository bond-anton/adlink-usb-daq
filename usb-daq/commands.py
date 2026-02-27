from enum import Enum


class ReqType(Enum):
    WRITE = 0x40
    READ = 0xC0


class WriteCmd(Enum):
    FW = {"req": 0xA4, "wVal": 0x0001}
    B1 = {"req": 0xB1, "wVal": 0x0000}


class ReadCmd(Enum):
    B2 = {"req": 0xB2}


class B2wValues(Enum):
    _3FA0 = 0x3FA0
    _3FD0 = 0x3FD0
    _DF00 = 0xDF00
    _DF04 = 0xDF04
    _D8D4 = 0xD8D4
    _D8D8 = 0xD8D8
    _D9F4 = 0xD9F4
