#!/usr/bin/env python
# coding: utf-8

import math

try:
    import smbus
    SMBUS_AVAILABLE = True
except ImportError:
    SMBUS_AVAILABLE = False


class YB_Pcb_Car:

    def get_i2c_device(self, address, i2c_bus):
        self._addr = address
        return smbus.SMBus(i2c_bus)

    def __init__(self):
        if not SMBUS_AVAILABLE:
            print("SMBus not available (running without hardware)")
            self._device = None
            return
        self._device = self.get_i2c_device(0x16, 1)

    def write_u8(self, reg, data):
        if not SMBUS_AVAILABLE:
            return
        self._device.write_byte_data(self._addr, reg, data)

    def write_array(self, reg, data):
        if not SMBUS_AVAILABLE:
            return
        self._device.write_i2c_block_data(self._addr, reg, data)

    def Ctrl_Car(self, l_dir, l_speed, r_dir, r_speed):
        self.write_array(0x01, [l_dir, l_speed, r_dir, r_speed])

    def Car_Run(self, speed1, speed2):
        self.Ctrl_Car(1, speed1, 1, speed2)

    def Car_Back(self, speed1, speed2):
        self.Ctrl_Car(0, speed1, 0, speed2)

    def Car_Left(self, speed1, speed2):
        self.Ctrl_Car(0, speed1, 1, speed2)

    def Car_Right(self, speed1, speed2):
        self.Ctrl_Car(1, speed1, 0, speed2)

    def Car_Stop(self):
        self.write_u8(0x02, 0x00)

    def Ctrl_Servo(self, id, angle):
        angle = max(0, min(180, angle))
        self.write_array(0x03, [id, angle])
