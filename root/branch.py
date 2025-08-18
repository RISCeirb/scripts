###
 # File: branch.py                                                             #
 # Created Date: 2024-11-13 09:29:59 am                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2025-03-06 01:14:32 pm                                       #
 # Modified By: Mathieu Escouteloup                                            #
 # Email: mathieu.escouteloup@ims-bordeaux.com                                 #
 # -----                                                                       #
 # License: See LICENSE.md                                                     #
 # Copyright (c) 2025 HerdWare                                                 #
 # -----                                                                       #
 # Description:                                                                #
###


import argparse
import os
import sys
import time


parser = argparse.ArgumentParser(description="HerdWare branch manager")

parser.add_argument("-c", "--CMD", help="Command", default="update")
parser.add_argument("-r", "--REMOTE", help="Remote", default="gitlab")
parser.add_argument("-bc", "--BRANCH_CUR", help="Current branch", default="riscv")
parser.add_argument("-bs", "--BRANCH_SRC", help="Main branch", default="riscv")
parser.add_argument("--SLEEP", help="Sleep time", type=int, default=0)

ARGS = parser.parse_args()
PRJ_DIR = os.getcwd()

submodules = [
  #Path                   Git
  ["/",                   "root"                ],
  ["/hw/common",          "hw/common"           ],
  ["/hw/core/betizu",     "hw/core-betizu"      ],
  ["/hw/core/aubrac",     "hw/core-aubrac"      ],
  ["/hw/core/salers",     "hw/core-salers"      ],
  ["/hw/mem/corn",        "hw/mem-corn"         ],
  ["/hw/mem/hay",         "hw/mem-hay"          ],
  ["/hw/io",              "hw/io"               ],
  ["/hw/pltf/estive",     "hw/pltf-estive"      ],
  ["/sw/HAL",             "sw/hal"              ],
  ["/sw/bench-isa",       "sw/bench-isa"        ],
  ["/sw/bare",            "sw/bare"             ],
  ["/sw/examples",        "sw/examples"         ],
  ["/sw/embench-iot",     "sw/embench-iot"      ],
  ["/sw/secbench/time",   "sw/secbench/time"    ],
  ["/sw/secbench/power",  "sw/secbench/power"   ],
  ["/scripts",            "scripts"             ]
]

for sub in submodules:
  print("Move in: " + sub[0])
  os.chdir(PRJ_DIR + sub[0])

  if (ARGS.SLEEP > 0):
    time.sleep(ARGS.SLEEP)

  if (ARGS.CMD == "create"):
    os.system("git checkout -b " + ARGS.BRANCH_CUR)
    os.system("git pull -v " + ARGS.REMOTE + " " + ARGS.BRANCH_SRC)
    os.system("git push -v " + ARGS.REMOTE + " " + ARGS.BRANCH_CUR)
  if (ARGS.CMD == "delete"):
    os.system("git branch -d " + ARGS.BRANCH_CUR)
    os.system("git push " + ARGS.REMOTE +  " -d " + ARGS.BRANCH_CUR)
  if (ARGS.CMD == "delete-remote"):
    os.system("git push " + ARGS.REMOTE +  " -d " + ARGS.BRANCH_CUR)
  if (ARGS.CMD == "push"):
    os.system("git checkout " + ARGS.BRANCH_CUR)
    os.system("git push -v " + ARGS.REMOTE +  " " + ARGS.BRANCH_CUR)
  if (ARGS.CMD == "update"):
    os.system("git checkout " + ARGS.BRANCH_CUR)
    os.system("git config pull.rebase false")
    os.system("git pull -v " + ARGS.REMOTE + " " + ARGS.BRANCH_CUR)
    os.system("git pull -v " + ARGS.REMOTE + " " + ARGS.BRANCH_SRC)
    os.system("git submodule init")
    os.system("git submodule update")


