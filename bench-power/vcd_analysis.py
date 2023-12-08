'''
File: vcd_analysis.py
Created Date: 2023-04-03 06:23:18 pm
Author: Mathieu Escouteloup
-----
Last Modified: 2023-07-03 03:00:52 pm
Modified By: Mathieu Escouteloup
-----
License: See LICENSE.md
Copyright (c) 2023 HerdWare
-----
Description: 
'''


import sys
from vcdvcd import VCDVCD


DATA32_TRANS = [
  ['0x04ab7a33', '0xbcec8fc3', '0x632729e9', '0x14e64636', '0x58f8b056', '0x295a9a0e', '0x22216bf6', '0xadc541d7'],  
]
#CYCLE_SIG = 'TOP.io_o_dfp_cycle[63:0]'
CYCLE_SIG = 'TOP.io_o_dbg_aubrac_0_csr_riscv_cycle[63:0]'
# TAG_SIG = 'TOP.io_o_dfp'
# TAG_SIG = ''
TAG_SIG = 'm_pipe.m_back'
# TAG_SIG = 'm_pipe.m_back.m_wb'
TRIGGER_USE = True
TRIGGER_SIG = 'TOP.io_b_gpio_2_out[31:0]'
TRIGGER_BIT = 29

vcdfile = sys.argv[1]
vcd = VCDVCD(vcdfile)

cycle_name = CYCLE_SIG
cycle_sig = {}
cycle_max = 0
trigger_name = TRIGGER_SIG
trigger_sig = {}
dfp_name = []
dfp_sig = {}
trans_dict = {}
trans_sig = []

# Recovers dfp signals names
for sig in vcd.references_to_ids.keys():
  if (sig == CYCLE_SIG):
    print("Cycle signal found.")
  elif (sig == TRIGGER_SIG):
    print("Trigger signal found.")
  elif TAG_SIG in sig:
    dfp_name.append(sig)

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

# Processes the information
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
      for d32_grp in DATA32_TRANS:
        for d32_old in d32_grp:
          for d32_cur in d32_grp:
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
                    # Cycle
                    cycle = int(cycle_sig[sig[0]], 0)
                    if (cycle > cycle_max):
                      cycle_max = cycle

                    # Trigger
                    trigger_val = False
                    if (not TRIGGER_USE):
                      trigger_val = True
                    trigger_cycle = 0
                    for s in trigger_sig:
                      s_cycle = int(cycle_sig[s], 0)
                      if ((s_cycle <= cycle) and (s_cycle > trigger_cycle)):
                        trigger_val = (trigger_sig[s][len(trigger_sig[s]) - TRIGGER_BIT - 1] == '1')
                        trigger_cycle = s_cycle

                    # Save
                    if (trigger_val):
                      print("Transition match found.")
                      if cycle in trans_dict:
                        trans_dict[cycle].append([name, old, cur, d32_old, d32_cur])
                      else:
                        trans_dict[cycle] = [
                          [name, old, cur, d32_old, d32_cur]
                        ]
                      
                      if name not in trans_sig:
                        trans_sig.append(name)

# Displays in rising order
print("\n")
for c in range(cycle_max + 1):
  if c in trans_dict:
    print("Transition found:")
    print("- Cycle: " + str(c))
    for t in trans_dict[c]:
      print("- Signal: " + t[0])
      print("- Values: " + str(t[3]) + " -> " + str(t[4]))
      print("- Full: " + str(t[1]) + " -> " + str(t[2]))

# Displays leaky signals
trans_sig.sort()
print("\n")
print("Number of leaky signals: " + str(len(trans_sig)))
for s in trans_sig:
  print(s)

# # Displays for manual debug
# print(dfp_name)
# for name in dfp_name:
#   for v in dfp_sig[name]:
#     print(v)