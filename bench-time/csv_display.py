###
 # File: csv_display.py                                                        #
 # Created Date: 2023-12-11 11:20:03 am                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2023-12-11 05:24:45 pm                                       #
 # Modified By: Mathieu Escouteloup                                            #
 # Email: mathieu.escouteloup@ims-bordeaux.com                                 #
 # -----                                                                       #
 # License: See LICENSE.md                                                     #
 # Copyright (c) 2023 HerdWare                                                 #
 # -----                                                                       #
 # Description:                                                                #
###


import sys
import csv
import math
from matplotlib import pyplot as plt
from matplotlib import colors

timetype = sys.argv[1]
csvname = sys.argv[2]
pngname = sys.argv[3]
csvdata = []

timearray = []
timeline = []
element = 0

with open(csvname, newline='') as csvfile:
  csvdata = next(csv.reader(csvfile))
  csvdata.remove(' ')

  element = int(math.sqrt(len(csvdata)))
  if (timetype == "array"):
    for t0 in range(element):
      line = []
      for t1 in range(element):
        line.append(int(csvdata[t0 * element + t1]))
      timearray.append(line)
  if (timetype == "line"):
    for t0 in range(len(csvdata)):
      timeline.append(int(csvdata[t0]))

print(timetype)
if (timetype == "array"):
  plt.figure(figsize=(element, element))
  c = plt.imshow(timearray)
  xlist = range(element)
  ylist = range(element)

if (timetype == "line"):
  plt.figure(figsize=((len(timeline)), 1))
  c = plt.imshow([timeline])
  xlist = range(len(timeline))
  ylist = [0]

print(timetype)
plt.colorbar(c)
plt.title('Measured timings by spy from trojan.', fontweight ="bold", pad=40) 
plt.xlabel("Trojan")
plt.xticks(xlist)
plt.ylabel("Spy")
plt.yticks(ylist)
#plt.show()
print(timetype)
plt.savefig(pngname)
print(timetype)