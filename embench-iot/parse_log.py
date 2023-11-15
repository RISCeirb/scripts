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
  test_speed_norm = 1
  test_speed_rel = 1

  # Read log files
  for l in lines:
      if (l[0:11] == "TEST NAME: "):
        test_name = l[11:]
        test_name = test_name.replace("\n", "")
      if (l[0:13] == "Real cycles: "):
        test_cycle = int(l[13:])

        if (test_name != ""):
          TEST[c][0][test_name] = [test_cycle, 0.0, 0.0, 0.0]
          test_name = ""
          test_cycle = 0

  # Computes normalized/relative speed
  if (len(TEST[c][0]) > 0):
    for t in TEST[c][0]:
      TEST[c][0][t][1] = TEST[c][0][t][0] * (1/(FREQ_MHZ * 1000000))
      TEST[c][0][t][2] = TEST[c][0][t][1] / FREQ_MHZ
      test_speed_norm = test_speed_norm * TEST[c][0][t][2]
      if t in REF:
        TEST[c][0][t][3] = REF[t][0] / TEST[c][0][t][2]
        test_speed_rel = test_speed_rel * TEST[c][0][t][3]
      else:
        TEST[c][0][t][3] = 1.0

    # Normalized speed
    TEST[c].append(pow(test_speed_norm, 1/len(TEST[c][0])))
    # Relative speed
    TEST[c].append(pow(test_speed_rel, 1/len(REF)))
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
        TEST[ccmp][3][cref] = []
        TEST[ccmp][3][cref].append({})
        for t in TEST[ccmp][0]:
          if t in TEST[cref][0]:
            nsametest = nsametest + 1
            TEST[ccmp][3][cref][0][t] = TEST[cref][0][t][2] / TEST[ccmp][0][t][2]
            speed_rel = speed_rel * TEST[ccmp][3][cref][0][t]
          else:
            TEST[ccmp][3][cref][0][t] = 1.0
        TEST[ccmp][3][cref].append(nsametest)
        TEST[ccmp][3][cref].append(pow(speed_rel, 1/nsametest))
        



# Display final report
if (USE_DISPLAY_REPORT):
  print ("FINAL REPORT:")
  for c in TEST:
    print("HARDWARE CONFIGURATION (HW_CFG): " + c)
    print("FREQUENCY (MHZ): " + str(CONFIG[c][0]))
    print("Normalized speed: " + "{:.3f}".format(TEST[c][1]))
    print("Relative speed:   " + "{:.3f}".format(TEST[c][2]))
    if (len(TEST) > 1):
        for cref in TEST[c][3]:
          print(cref + ":   " + "{:.3f}".format(TEST[c][3][cref][2]))
            
    print("Individual test results:")
    for t in TEST[c][0]:
      print("  " + t + ": ")
      print("    Cycles:           " + str(TEST[c][0][t][0]))
      print("    Time(s):          " + "{:.3f}".format(TEST[c][0][t][1]))
      print("    Normalized speed: " + "{:.3f}".format(TEST[c][0][t][2]))
      print("    Relative speed:   " + "{:.3f}".format(TEST[c][0][t][3]))
      if (len(TEST) > 1):
        for cref in TEST[c][3]:
          if t in TEST[c][3][cref][0]:
            print("    " + cref + ":   " + "{:.3f}".format(TEST[c][3][cref][0][t]))

if (USE_COMPARE_REPORT):
  print("\n")
  if (len(TEST) > 1):
    print("              ", end="")
    print("   Reference  ", end=" ")
    for cref in TEST:
      print(cref, end=" ")
    print("\n", end="")

    for ccmp in TEST:
      print(ccmp, end=" ")
      print('{:^14s}'.format("{:.3f}".format(TEST[ccmp][2])), end=" ")
      for cref in TEST:
        if (ccmp != cref):
          print('{:^14s}'.format("{:.3f}".format(TEST[ccmp][3][cref][2])), end=" ")
          #print("0.000", end=" ")
        else:
          print('{:^14s}'.format("X.XXX"), end=" ")
          #print("1.000", end=" ")
      print("\n", end="")






# HW_CFG = "WAESP32AU1V000"
# #if (len(sys.argv) > 1):
# #  HW_CFG = sys.argv[1]
# #  print(sys.argv[1])
# 
# FREQ_MHZ = 1
# #if (len(sys.argv) > 1):
# #  FREQ_MHZ = int(sys.argv[2])
# #  print(sys.argv[2])
# 
# 
# 
# 
# # Using readlines()
# file1 = open("logs/" + HW_CFG + ".log", 'r')
# Lines = file1.readlines()
#  
# count = 0
# # Strips the newline character
# test = {}
# test_name = ""
# test_cycle = 0
# test_speed_norm = 1
# test_speed_rel = 1
# 
# for line in Lines:
#     if (line[0:11] == "TEST NAME: "):
#       test_name = line[11:]
#       test_name = test_name.replace("\n", "")
#     if (line[0:13] == "Real cycles: "):
#       test_cycle = int(line[13:])
# 
#       if (test_name != ""):
#         test[test_name] = [test_cycle, 0.0, 0.0, 0.0]
#         test_name = ""
#         test_cycle = 0
# 
# if (len(test) > 0):
#   for t in test:
#     test[t][1] = test[t][0] * (1/(FREQ_MHZ * 1000000))
#     test[t][2] = test[t][1] / FREQ_MHZ
#     test_speed_norm = test_speed_norm * test[t][2]
#     if t in REF:
#       test[t][3] = REF[t][0] / test[t][2]
#       test_speed_rel = test_speed_rel * test[t][3]
#     else:
#       test[t][3] = 1.0
# 
#   test_speed_norm = pow(test_speed_norm, 1/len(test))
#   test_speed_rel = pow(test_speed_rel, 1/len(REF))
# else:
#   print("No detected test.")
# 
# for t in test:
#   print(t + ": " + str(test[t]))
# 
# print(test_speed_norm)
# print(test_speed_rel)