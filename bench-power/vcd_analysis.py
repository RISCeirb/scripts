###
 # File: vcd_analysis.py                                                       #
 # Created Date: 2023-12-08 03:12:11 pm                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2024-01-29 10:49:59 am                                       #
 # Modified By: Mathieu Escouteloup                                            #
 # Email: mathieu.escouteloup@ims-bordeaux.com                                 #
 # -----                                                                       #
 # License: See LICENSE.md                                                     #
 # Copyright (c) 2024 HerdWare                                                 #
 # -----                                                                       #
 # Description:                                                                #
###

import sys
from vcdvcd import VCDVCD
from matplotlib import pyplot as plt

DATA32 = [
#  ['0x04ab7a33', '0xbcec8fc3', '0x632729e9', '0x14e64636', '0x58f8b056', '0x295a9a0e', '0x22216bf6', '0xadc541d7'],  
  ['0x04ab7a33', '0xbcec8fc3', '0x632729e9', '0x14e64636'],  
]
CYCLE_SIG = 'TOP.io_o_sim_hart_0_csr_riscv_cycle[63:0]'
SIG_INCLUDE = [
  'm_pipe.m_back'
]
SIG_EXCLUDE = [
  'sbe'
]
TRIGGER_USE = True
TRIGGER_SIG = 'TOP.io_b_gpio_2_out[31:0]'
TRIGGER_BIT = 29
SEARCH_DATA = True
SEARCH_TRANS = True
DISPLAY_ZERO = True

vcdname = sys.argv[1]
vcd = VCDVCD(vcdname)
pngpath = sys.argv[2]

cycle_name = CYCLE_SIG
cycle_sig = {}
cycle_max = 0
trigger_name = TRIGGER_SIG
trigger_sig = {}
dfp_name = []
dfp_sig = {}
test_list = {}
dvcd_dict = {}
ddyn_dict = {}
ddyn_sig = {}
dstat_dict = {}
trans_dict = {}
trans_sig = {}

# Recovers dfp signals names
print("Analyzes the .vcd file...")
for sig in vcd.references_to_ids.keys():
  if (sig == CYCLE_SIG):
    print("Cycle signal found.")
  elif (sig == TRIGGER_SIG):
    print("Trigger signal found.")
  else:
    use = True
    for sigi in SIG_INCLUDE:
     if sigi not in sig:
      use = False
    for sige in SIG_EXCLUDE:
     if sige in sig:
      use = False
    if use:
      dfp_name.append(sig)

# ******************************
#       DATA ORGANIZATION
# ******************************
print("Organizes data...")
# Stores cycle value for each clock cycle
for val in vcd[cycle_name].tv:
  cycle_sig[val[0]] = '0x{0:0{1}x}'.format(int(val[1], 2), 8)

# Stores trigger value for each clock cycle
for val in vcd[trigger_name].tv:
  trigger_sig[val[0]] = val[1]

# Stores all dfp signals values
for name in dfp_name:
  dfp_sig[name] = []
  for tv in vcd[name].tv:
    if (len(tv[1]) > 32):
      hex_str = ""
      bin_str = tv[1]
      while (len(bin_str) > 0):
        if (len(bin_str) > 32):
          word = bin_str[(len(bin_str) - 32):]
          bin_str = bin_str[0:(len(bin_str) - 32)]
          hex_str = '{0:0{1}x}'.format(int(word, 2), 8) + hex_str
        else:
          word = bin_str
          bin_str = ""
          hex_str = '0x{0:0{1}x}'.format(int(word, 2), 8) + hex_str
      dfp_sig[name].append([tv[0], hex_str])
    else:
      dfp_sig[name].append([tv[0], '0x{0:0{1}x}'.format(int(tv[1], 2), 8)])

# ******************************
#        TESTS DETECTION
# ******************************
trigger_val = False
test_num = 0
for s in trigger_sig:
  s_cycle = int(cycle_sig[s], 0)
  if ((trigger_sig[s][len(trigger_sig[s]) - TRIGGER_BIT - 1] == '1')):
    test_list[test_num] = [s_cycle]
    trigger_val = True
  elif (trigger_val):
    test_list[test_num].append(s_cycle)
    trigger_val = False
    test_num = test_num + 1

for num in test_list:
  dvcd_dict[num] = {}
  ddyn_dict[num] = {}
  ddyn_sig[num] = []
  dstat_dict[num] = {}
  trans_dict[num] = {}
  trans_sig[num] = []

# ******************************
#           PROCESS
# ******************************
print("Processes data...")

# Initializes processed arrays
for test_num in test_list:
  dvcd_dict[test_num] = []
  ddyn_dict[test_num] = []
  dstat_dict[test_num] = []
  trans_dict[test_num] = []
  for cycle in range(test_list[test_num][1] - test_list[test_num][0]):
    dvcd_dict[test_num].append({})
    ddyn_dict[test_num].append({})
    dstat_dict[test_num].append({})
    trans_dict[test_num].append({})

# Adds data for change values
for name in dfp_name:
  first = True
  old = ''
  cur = ''

  for sig in dfp_sig[name]: 
    if (first):
      first = False
      cur = sig[1]
    else:
      old = cur
      cur = sig[1]

      old_index = 0
      cur_index = 0
      for d32_grp in DATA32:
        for d32_cur in d32_grp:
          # Cycle
          cycle = 0
          if (sig[0] in cycle_sig):
            cycle = int(cycle_sig[sig[0]], 0)
            if (cycle > cycle_max):
              cycle_max = cycle

          # Test
          trigger_val = False
          test_num = 0
          for num in test_list:
            if ((cycle >= test_list[num][0]) and (cycle < test_list[num][1])):
              trigger_val = True
              test_num = num
          test_cycle = cycle - test_list[test_num][0]

          # Searches new direct data
          if (SEARCH_DATA):
            if (trigger_val):
              dvcd_dict[test_num][test_cycle][name] = [cur, d32_cur]
              try:
                cur_index = cur[2:].index(d32_cur[2:])
              except ValueError:
                pass
              else:
                print("Direct data found.")
                ddyn_dict[test_num][test_cycle][name] = [cur, d32_cur]
                if name not in ddyn_sig[test_num]:
                  ddyn_sig[test_num].append(name)

          # Searches transitions
          if (SEARCH_TRANS):
            for d32_old in d32_grp:
              if (d32_old != d32_cur):
                try:
                  old_index = old[2:].index(d32_old[2:])
                except ValueError:
                  pass
                else:
                  try:
                    cur_index = cur[2:].index(d32_cur[2:])
                  except ValueError:
                    pass
                  else:
                    if (old_index == cur_index):
                      if (trigger_val):
                        print("Transition match found.")
                        trans_dict[test_num][test_cycle][name] = [old, cur, d32_old, d32_cur]
                        if name not in trans_sig[test_num]:
                          trans_sig[test_num].append(name)

# Propagates static data values
for test_num in test_list:
  for test_cycle in range(test_list[test_num][1] - test_list[test_num][0]):
    if (test_cycle == 0):
      dstat_dict[test_num][0] = ddyn_dict[test_num][0]
    else:
      dstat_dict[test_num][test_cycle] = ddyn_dict[test_num][test_cycle]
      for sig in dstat_dict[test_num][test_cycle - 1]:
#        if (sig not in dstat_dict[test_num][test_cycle - 1]) and (sig not in dvcd_dict[test_num][test_cycle]):
        if (sig in dstat_dict[test_num][test_cycle - 1]) and (sig not in dvcd_dict[test_num][test_cycle]):
          dstat_dict[test_num][test_cycle][sig] = dstat_dict[test_num][test_cycle - 1][sig]

# ******************************
#            REPORT
# ******************************
print("\n")

# Displays in rising order
for test_num in test_list:
  print("Test number: " + str(test_num))
  for test_cycle in range(test_list[test_num][1] - test_list[test_num][0]):
    if (SEARCH_DATA):
      if (len(ddyn_dict[test_num][test_cycle]) > 0):
        print("Dynamic direct data found:")
        print("- Cycle: " + str(test_list[test_num][0] + test_cycle))
        for sig in ddyn_dict[test_num][test_cycle]:
          sig_info = ddyn_dict[test_num][test_cycle][sig]
          print("- Signal: " + sig)
          print("- Values: " + str(sig_info[1]))
          print("- Full: " + str(sig_info[0]))

    if (SEARCH_TRANS):
      if (len(trans_dict[test_num][test_cycle]) > 0):
        print("Transition found:")
        print("- Cycle: " + str(test_list[test_num][0] + test_cycle))
        for sig in trans_dict[test_num][test_cycle]:
          sig_info = trans_dict[test_num][test_cycle][sig]
          print("- Signal: " + sig)
          print("- Values: " + str(sig_info[2]) + " -> " + str(sig_info[3]))
          print("- Full: " + str(sig_info[0]) + " -> " + str(sig_info[1]))

# Displays leaky signals
ddyn_sig_all = []
trans_sig_all = []
for test_num in test_list:
  print("")
  print("Test number: " + str(test_num))
  if (SEARCH_DATA):
    ddyn_sig[test_num].sort()
    print("Number of leaky signals (dynamic direct data): " + str(len(ddyn_sig[test_num])))
    for s in ddyn_sig[test_num]:
      print(s)
      if s not in ddyn_sig_all:
        ddyn_sig_all.append(s)

  if (SEARCH_TRANS):
    trans_sig[test_num].sort()
    print("")
    print("Number of leaky signals (transitions): " + str(len(trans_sig[test_num])))
    for s in trans_sig[test_num]:
      print(s)
      if s not in trans_sig_all:
        trans_sig_all.append(s)

print("")
print("Global result (all tests):")
if (SEARCH_DATA):
  ddyn_sig_all.sort()
  print("Number of leaky signals (dynamic direct data): " + str(len(ddyn_sig_all)))
  for s in ddyn_sig_all:
    print(s)
if (SEARCH_TRANS):
  trans_sig_all.sort()
  print("")
  print("Number of leaky signals (transitions): " + str(len(trans_sig_all)))
  for s in trans_sig_all:
    print(s)

# ******************************
#            DISPLAY
# ******************************
ddyn_graph = {}
dstat_graph = {}
trans_graph = {}
for test_num in test_list:
  ddyn_graph[test_num] = []
  dstat_graph[test_num] = []
  trans_graph[test_num] = []
  for d32_grp in range(len(DATA32)):
    ddyn_graph[test_num].append([])
    dstat_graph[test_num].append([])
    trans_graph[test_num].append([])
    # Direct data
    for d32 in range(len(DATA32[d32_grp]) + 1):
      ddyn_graph[test_num][d32_grp].append([])
      dstat_graph[test_num][d32_grp].append([])
      for test_cycle in range(test_list[test_num][1] - test_list[test_num][0]):
        ddyn_graph[test_num][d32_grp][d32].append(0)
        dstat_graph[test_num][d32_grp][d32].append(0)
    # Transition
    for d32_0 in range(len(DATA32[d32_grp])):
      trans_graph[test_num][d32_grp].append([])
      for d32_1 in range(len(DATA32[d32_grp]) - 1):
        trans_graph[test_num][d32_grp][d32_0].append([])
        for test_cycle in range(test_list[test_num][1] - test_list[test_num][0]):
          trans_graph[test_num][d32_grp][d32_0][d32_1].append(0)
    trans_graph[test_num][d32_grp].append([])
    for test_cycle in range(test_list[test_num][1] - test_list[test_num][0]):
      trans_graph[test_num][d32_grp][len(DATA32[d32_grp])].append(0)

  for test_cycle in range(test_list[test_num][1] - test_list[test_num][0]):
    for d32_grp in range(len(DATA32)):
      # Direct data
      for d32 in range(len(DATA32[d32_grp])):
        for s in ddyn_dict[test_num][test_cycle]:
          if (ddyn_dict[test_num][test_cycle][s][1] == DATA32[d32_grp][d32]):
            ddyn_graph[test_num][d32_grp][d32][test_cycle] = ddyn_graph[test_num][d32_grp][d32][test_cycle] + 1
            ddyn_graph[test_num][d32_grp][len(DATA32[d32_grp])][test_cycle] = ddyn_graph[test_num][d32_grp][len(DATA32[d32_grp])][test_cycle] + 1

        for s in dstat_dict[test_num][test_cycle]:
          if (dstat_dict[test_num][test_cycle][s][1] == DATA32[d32_grp][d32]):
            dstat_graph[test_num][d32_grp][d32][test_cycle] = dstat_graph[test_num][d32_grp][d32][test_cycle] + 1
            dstat_graph[test_num][d32_grp][len(DATA32[d32_grp])][test_cycle] = dstat_graph[test_num][d32_grp][len(DATA32[d32_grp])][test_cycle] + 1
      # Transition
      for d32_0 in range(len(DATA32[d32_grp])):
        for d32_1 in range(len(DATA32[d32_grp])):
          if (d32_0 != d32_1):
            for s in trans_dict[test_num][test_cycle]:
              if (trans_dict[test_num][test_cycle][s][2] == DATA32[d32_grp][d32_0]) and (trans_dict[test_num][test_cycle][s][3] == DATA32[d32_grp][d32_1]):
                if (d32_1 > d32_0):
                  trans_graph[test_num][d32_grp][d32_0][d32_1 - 1][test_cycle] = trans_graph[test_num][d32_grp][d32_0][d32_1 - 1][test_cycle] + 1
                else:
                  trans_graph[test_num][d32_grp][d32_0][d32_1][test_cycle] = trans_graph[test_num][d32_grp][d32_0][d32_1][test_cycle] + 1
                trans_graph[test_num][d32_grp][len(DATA32[d32_grp])][test_cycle] = trans_graph[test_num][d32_grp][len(DATA32[d32_grp])][test_cycle] + 1

for test_num in test_list:
  for d32_grp in range(len(DATA32)):
    for d32 in range(len(DATA32[d32_grp])):
      if (DISPLAY_ZERO or any(ddyn_graph[test_num][d32_grp][d32])):
        plt.clf()
        plt.plot(ddyn_graph[test_num][d32_grp][d32])
        plt.savefig(pngpath + "/test" + str(test_num) + "_ddyn_" + str(d32_grp) + "_" + DATA32[d32_grp][d32] + ".png")
      if (DISPLAY_ZERO or any(dstat_graph[test_num][d32_grp][d32])):
        plt.clf()
        plt.plot(dstat_graph[test_num][d32_grp][d32])
        plt.savefig(pngpath + "/test" + str(test_num) + "_dstat_" + str(d32_grp) + "_" + DATA32[d32_grp][d32] + ".png")
    if (DISPLAY_ZERO or any(ddyn_graph[test_num][d32_grp][len(DATA32[d32_grp])])):
      plt.clf()
      plt.plot(ddyn_graph[test_num][d32_grp][len(DATA32[d32_grp])])
      plt.savefig(pngpath + "/test" + str(test_num) + "_ddyn_" + str(d32_grp) + "_" + "any" + ".png")
    if (DISPLAY_ZERO or any(dstat_graph[test_num][d32_grp][len(DATA32[d32_grp])])):
      plt.clf()
      plt.plot(dstat_graph[test_num][d32_grp][len(DATA32[d32_grp])])
      plt.savefig(pngpath + "/test" + str(test_num) + "_dstat_" + str(d32_grp) + "_" + "any" + ".png")
 
    for d32_0 in range(len(DATA32[d32_grp])):
      for d32_1 in range(len(DATA32[d32_grp])):
        if (d32_0 != d32_1):          
          if (d32_1 > d32_0):
            if (DISPLAY_ZERO or any(trans_graph[test_num][d32_grp][d32_0][d32_1 - 1])):
              plt.clf()
              plt.plot(trans_graph[test_num][d32_grp][d32_0][d32_1 - 1])     
              plt.savefig(pngpath + "/test" + str(test_num) + "_trans_" + str(d32_grp) + "_" + DATA32[d32_grp][d32_0] + "_to_" + DATA32[d32_grp][d32_1] + ".png")      
          else:
            if (DISPLAY_ZERO or any(trans_graph[test_num][d32_grp][d32_0][d32_1])):
              plt.clf()
              plt.plot(trans_graph[test_num][d32_grp][d32_0][d32_1])
              plt.savefig(pngpath + "/test" + str(test_num) + "_trans_" + str(d32_grp) + "_" + DATA32[d32_grp][d32_0] + "_to_" + DATA32[d32_grp][d32_1] + ".png")   

    if (DISPLAY_ZERO or any(trans_graph[test_num][d32_grp][len(DATA32[d32_grp])])):   
      plt.clf()    
      plt.plot(trans_graph[test_num][d32_grp][len(DATA32[d32_grp])])
      plt.savefig(pngpath + "/test" + str(test_num) + "_trans_" + str(d32_grp) + "_" + "any" + "_to_" + "any_merge" + ".png")

      plt.clf()
      for d32_0 in range(len(DATA32[d32_grp])):
        for d32_1 in range(len(DATA32[d32_grp])):
          if (d32_0 != d32_1):          
            if (d32_1 > d32_0):
              if (any(trans_graph[test_num][d32_grp][d32_0][d32_1 - 1])):
                plt.plot(trans_graph[test_num][d32_grp][d32_0][d32_1 - 1], label="op" + str(d32_0) + " ^ op" + str(d32_1), linewidth=0.5)                  
            else:
              if (any(trans_graph[test_num][d32_grp][d32_0][d32_1])):
                plt.plot(trans_graph[test_num][d32_grp][d32_0][d32_1], label="op" + str(d32_0) + " ^ op" + str(d32_1), linewidth=0.5) 
      plt.legend()
      plt.savefig(pngpath + "/test" + str(test_num) + "_trans_" + str(d32_grp) + "_" + "any" + "_to_" + "any_split" + ".png")            

# ******************************
#            DEBUG
# ******************************
# # Displays for manual debug
# print(dfp_name)
# for name in dfp_name:
#   for v in dfp_sig[name]:
#     print(v)