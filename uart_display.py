'''
File: uart_display.py
Created Date: 2023-02-26 08:53:02 pm
Author: Mathieu Escouteloup
-----
Last Modified: 2023-07-18 07:25:58 pm
Modified By: Mathieu Escouteloup
-----
License: See LICENSE.md
Copyright (c) 2023 HerdWare
-----
Description: 
'''


import serial 
import random
import time


serial_port = serial.Serial()

serial_port.baudrate = 230400
serial_port.port = '/dev/ttyUSB2'
serial_port.timeout = 1
serial_port.bytesize = serial.EIGHTBITS
serial_port.stopbits = serial.STOPBITS_ONE
serial_port.parity = serial.PARITY_EVEN

serial_port.open()

s_display = ""
if (serial_port.is_open):
  while (serial_port.in_waiting != 0):
    serial_port.reset_input_buffer()

  print ("START COMMUNICATION VIA UART:")

  v_str = ""

  while True:
    if (serial_port.in_waiting != 0):
      v_read = serial_port.read(1)
#      print(v_read)
      v_byte = bytes.decode(v_read, 'utf-8')
      v_str = v_str + v_byte
      if (v_byte == '\n'):
        print(v_str, end='')
        v_str = ""

  serial_port.close()
