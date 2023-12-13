###
 # File: parse_log.py                                                          #
 # Created Date: 2023-11-20 02:03:00 pm                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2023-12-11 09:50:02 am                                       #
 # Modified By: Mathieu Escouteloup                                            #
 # Email: mathieu.escouteloup@ims-bordeaux.com                                 #
 # -----                                                                       #
 # License: See LICENSE.md                                                     #
 # Copyright (c) 2023 HerdWare                                                 #
 # -----                                                                       #
 # Description:                                                                #
###


import sys

CONFIG = {}
TEST = {}
REF = {
  "aha-mont64"      :[4.004,  1.072 ],
  "crc32"           :[4.010,  0.284 ],
  "cubic"           :[3.931,  1.584 ],
  "edn"             :[4.010,  1.324 ],
  "huffbench"       :[4.120,  1.242 ],
  "matmult-int"     :[3.985,  0.492 ],
  "minver"          :[3.998,  1.168 ],
  "nbody"           :[2.808,  0.950 ],
  "nettle-aes"      :[4.026,  2.148 ],
  "nettle-sha256"   :[3.997,  3.396 ],
  "nsichneu"        :[4.001,  11.968],
  "picojpeg"        :[4.030,  6.964 ],
  "qrduino"         :[4.253,  5.814 ],
  "sglib-combined"  :[3.981,  2.272 ],
  "slre"            :[4.010,  2.200 ],
  "st"              :[4.080,  1.000 ],
  "statemate"       :[4.001,  4.484 ],
  "ud"              :[3.999,  0.720 ],
  "wikisort"        :[2.779,  4.296 ]
}
USE_DISPLAY_REPORT = True
USE_COMPARE_REPORT = True

# Arguments
PRJ_DIR = sys.argv[1]
for a in range(len(sys.argv) - 2):
  config = sys.argv[2 + a].split(" ")  
  CONFIG[config[0]] = [int(config[1])]

# First processing for each configuration
for c in CONFIG:
  HW_CFG = c
  FREQ_MHZ = CONFIG[c][0]

  logfile = open(PRJ_DIR + "/sim/" + HW_CFG + "/log/embench-iot.log", 'r')
  lines = logfile.readlines()
  
  TEST[c] = []
  TEST[c].append({})
  test_name = ""
  test_cycle = 0
  test_instr = 0
  test_speed_norm = 1
  test_speed_rel = 1

  # Read log files
  for l in lines:
      if (l[0:11] == "EXEC NAME: "):
        test_name = l[11:]
        test_name = test_name.replace("\n", "")
        test_cycle = 0
        test_instr = 0
        TEST[c][0][test_name] = [0, 0, 0.0, 0.0, 0.0, 1.0]
      if (l[0:13] == "Real cycles: "):
        test_cycle = int(l[13:])
        TEST[c][0][test_name][0] = test_cycle
          
      if (l[0:19] == "Real instructions: "):
        print("REALI")
        print(l)
        print(l[19:])
        test_instr = int(l[19:])
        TEST[c][0][test_name][1] = test_instr
        TEST[c][0][test_name][5] = (test_instr / test_cycle)

  # Computes normalized/relative speed
  if (len(TEST[c][0]) > 0):
    for t in TEST[c][0]:
      cpi = TEST[c][0][t][5]
      TEST[c][0][t][2] = TEST[c][0][t][0] * (1/(FREQ_MHZ * 1000000))
      TEST[c][0][t][3] = TEST[c][0][t][2] / FREQ_MHZ
      test_speed_norm = test_speed_norm * TEST[c][0][t][3]
      if t in REF:
        TEST[c][0][t][4] = REF[t][0] / TEST[c][0][t][3]
        test_speed_rel = test_speed_rel * TEST[c][0][t][4]
      else:
        TEST[c][0][t][4] = 1.0

    # Normalized speed
    TEST[c].append(pow(test_speed_norm, 1/len(TEST[c][0])))
    # Relative speed
    TEST[c].append(pow(test_speed_rel, 1/len(REF)))
    # CPI
    TEST[c].append(pow(cpi, 1/len(REF)))
  else:
    print("No detected test.")

# Compare hardware configurations:
if (len(TEST) > 1):
  for ccmp in TEST:
    TEST[ccmp].append({})
    for cref in TEST:
      if (cref != ccmp):
        print(ccmp + " compared with " + cref + ".")
        nsametest = 0
        speed_rel = 1.0
        TEST[ccmp][4][cref] = []
        TEST[ccmp][4][cref].append({})
        for t in TEST[ccmp][0]:
          if t in TEST[cref][0]:
            nsametest = nsametest + 1
            TEST[ccmp][4][cref][0][t] = TEST[cref][0][t][3] / TEST[ccmp][0][t][3]
            speed_rel = speed_rel * TEST[ccmp][4][cref][0][t]
          else:
            TEST[ccmp][4][cref][0][t] = 1.0
        TEST[ccmp][4][cref].append(nsametest)
        TEST[ccmp][4][cref].append(pow(speed_rel, 1/nsametest))
        
# Display final report
if (USE_DISPLAY_REPORT):
  print ("FINAL REPORT:")
  for c in TEST:
    print("HARDWARE CONFIGURATION (HW_CFG): " + c)
    print("FREQUENCY (MHZ): " + str(CONFIG[c][0]))
    print("Normalized speed: " + "{:.3f}".format(TEST[c][1]))
    print("Relative speed:   " + "{:.3f}".format(TEST[c][2]))
    if (len(TEST) > 1):
        for cref in TEST[c][4]:
          print(cref + ":   " + "{:.3f}".format(TEST[c][4][cref][2]))
            
    print("Individual test results:")
    for t in TEST[c][0]:
      print("  " + t + ": ")
      print("    Cycles:           " + str(TEST[c][0][t][0]))
      print("    Instructions:     " + str(TEST[c][0][t][1]))
      print("    Time(s):          " + "{:.3f}".format(TEST[c][0][t][2]))
      print("    Normalized speed: " + "{:.3f}".format(TEST[c][0][t][3]))
      print("    Relative speed:   " + "{:.3f}".format(TEST[c][0][t][4]))
      if (len(TEST) > 1):
        for cref in TEST[c][4]:
          if t in TEST[c][4][cref][0]:
            print("      " + cref + ": " + "{:.3f}".format(TEST[c][4][cref][0][t]))
      print("    CPI:              " + "{:.3f}".format(TEST[c][0][t][5]))

if (USE_COMPARE_REPORT):
  print("\n")
  if (len(TEST) > 1):
    print("              ", end="")
    print("      CPI     ", end=" ")
    print("   Reference  ", end=" ")
    for cref in TEST:
      print(cref, end=" ")
    print("\n", end="")

    for ccmp in TEST:
      print(ccmp, end=" ")
      print('{:^14s}'.format("{:.3f}".format(TEST[ccmp][0][t][5])), end=" ")
      print('{:^14s}'.format("{:.3f}".format(TEST[ccmp][2])), end=" ")
      for cref in TEST:
        if (ccmp != cref):
          print('{:^14s}'.format("{:.3f}".format(TEST[ccmp][4][cref][2])), end=" ")
          #print("0.000", end=" ")
        else:
          print('{:^14s}'.format("X.XXX"), end=" ")
          #print("1.000", end=" ")
      print("\n", end="")