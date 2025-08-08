###
 # File: uart_display.py                                                       #
 # Created Date: 2023-02-26 08:53:02 pm                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2025-02-15 07:40:22 am                                       #
 # Modified By: Mathieu Escouteloup                                            #
 # Email: mathieu.escouteloup@ims-bordeaux.com                                 #
 # -----                                                                       #
 # License: See LICENSE.md                                                     #
 # Copyright (c) 2024 - 2025 HerdWare                                          #
 # -----                                                                       #
 # Description:                                                                #
###

import argparse
import serial 
import random
import time
import sys


parser = argparse.ArgumentParser(description="SecBench Power CW305")

parser.add_argument("-p", "--PORT", help="Serial port", default="/dev/ttyUSB0")
parser.add_argument("-b", "--BAUD", help="Baud rate", type=int, default=230400)

ARGS = parser.parse_args()

ser = serial.Serial()
ser.baudrate = ARGS.BAUD
ser.port = ARGS.PORT
ser.timeout = 1
ser.bytesize = serial.EIGHTBITS
ser.stopbits = serial.STOPBITS_ONE
ser.parity = serial.PARITY_EVEN

ser.open()

s_display = ""
if (ser.is_open):
  while (ser.in_waiting != 0):
    ser.reset_input_buffer()

  print ("START COMMUNICATION VIA UART:")

  v_str = ""

  while True:
    if (ser.in_waiting != 0):
      v_read = ser.read(1)
#      print(v_read)
      v_byte = bytes.decode(v_read, 'utf-8')
      v_str = v_str + v_byte
      if (v_byte == '\n'):
        print(v_str, end='')
        v_str = ""

  ser.close()
