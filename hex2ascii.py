###
 # File: hex2ascii.py                                                          #
 # Created Date: 2023-02-26 08:53:02 pm                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2023-12-11 09:50:48 am                                       #
 # Modified By: Mathieu Escouteloup                                            #
 # Email: mathieu.escouteloup@ims-bordeaux.com                                 #
 # -----                                                                       #
 # License: See LICENSE.md                                                     #
 # Copyright (c) 2023 HerdWare                                                 #
 # -----                                                                       #
 # Description:                                                                #
###


import sys

hexname = sys.argv[1]
asciiname = sys.argv[2]

with open(hexname,'r') as f_hex:   
  with open(asciiname,'wb') as f_ascii: 
#    nline = 0  
    for line in f_hex:  
#      print("line = " + str(nline)) 
      for word in line.split():         
        f_ascii.write(bytearray.fromhex(word))
#      nline = nline + 1
