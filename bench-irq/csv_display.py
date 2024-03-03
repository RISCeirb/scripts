###
 # File: csv_display.py                                                        #
 # Created Date: 2023-12-11 11:20:03 am                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2024-02-27 05:02:16 pm                                       #
 # Modified By: Mathieu Escouteloup                                            #
 # Email: mathieu.escouteloup@ims-bordeaux.com                                 #
 # -----                                                                       #
 # License: See LICENSE.md                                                     #
 # Copyright (c) 2024 HerdWare                                                 #
 # -----                                                                       #
 # Description:                                                                #
###


import sys
import csv
import math
from matplotlib import pyplot as plt
from matplotlib import colors
from matplotlib.ticker import MaxNLocator

csvvalue = sys.argv[1]
csvname = sys.argv[2]
normvalue = int(sys.argv[3])
pngname = sys.argv[4]
csvdata = []

values = []
names = []

with open(csvvalue) as csvfile:
  for row in csv.reader(csvfile, delimiter=','):
    print(row)
    for v in row:
      if ((v != '') and (v != ' ')):
        values.append(int(v) - normvalue)
print(values)

with open(csvname) as csvfile:
  for row in csv.reader(csvfile, delimiter=';'):
    print(row)
    for n in row:
      if ((n != '') and (n != ' ')):
        names.append(n)
print(names)

print(len(values))
print(names)
print(values)

plt.clf()

ax = plt.figure().gca()
ax.yaxis.set_major_locator(MaxNLocator(integer=True))

x = range(len(values))
y = values
plt.xticks(ticks=x, labels=names, rotation=60)
plt.plot(x, y)
plt.subplots_adjust(bottom=0.3)
#plt.show()
plt.savefig(pngname)