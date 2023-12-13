###
 # File: udp_display.py                                                        #
 # Created Date: 2023-07-25 11:26:41 am                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2023-12-11 09:51:25 am                                       #
 # Modified By: Mathieu Escouteloup                                            #
 # Email: mathieu.escouteloup@ims-bordeaux.com                                 #
 # -----                                                                       #
 # License: See LICENSE.md                                                     #
 # Copyright (c) 2023 HerdWare                                                 #
 # -----                                                                       #
 # Description:                                                                #
###


import socket

UDP_IP = "192.168.1.29"
UDP_PORT = 1810

sock = socket.socket(socket.AF_INET, # Internet
                     socket.SOCK_DGRAM) # UDP
sock.bind((UDP_IP, UDP_PORT))

while True:
    data, addr = sock.recvfrom(1024) # buffer size is 1024 bytes
    print(addr)
    print(data)
    print("received message: %s" % data)