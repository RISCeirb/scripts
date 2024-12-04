###
 # File: branch.py                                                             #
 # Created Date: 2024-11-13 09:29:59 am                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2024-12-04 11:01:49 am                                       #
 # Modified By: Mathieu Escouteloup                                            #
 # Email: mathieu.escouteloup@ims-bordeaux.com                                 #
 # -----                                                                       #
 # License: See LICENSE.md                                                     #
 # Copyright (c) 2024 HerdWare                                                 #
 # -----                                                                       #
 # Description:                                                                #
###


import os
import sys
import time


PRJ_DIR = os.getcwd()
COMMAND="update"
BRANCH_PRJ="riscv"
BRANCH_DEP="riscv"
REMOTE_NAME="gitlab"
SLEEP_SEC=0

if (len(sys.argv) > 1):
  COMMAND=sys.argv[1]
if (len(sys.argv) > 2):
  BRANCH_PRJ=sys.argv[2]
if (len(sys.argv) > 3):
  BRANCH_DEP=sys.argv[3]
if (len(sys.argv) > 4):
  REMOTE_NAME=sys.argv[4]
if (len(sys.argv) > 5):
  SLEEP_SEC=int(sys.argv[5])

submodules = [
  #Path                   Git
  ["/",                   "root"                ],
  ["/hw/common",          "hw/common"           ],
  ["/hw/core/betizu",     "hw/core-betizu"      ],
  ["/hw/core/aubrac",     "hw/core-aubrac"      ],
  ["/hw/core/salers",     "hw/core-salers"      ],
  ["/hw/mem/hay",         "hw/mem-hay"          ],
  ["/hw/io",              "hw/io"               ],
  ["/hw/pltf/estive",     "hw/pltf-estive"      ],
  ["/sw/lib-herd",        "sw/lib-herd"         ],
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

  if (SLEEP_SEC > 0):
    time.sleep(SLEEP_SEC)

  if (COMMAND == "create"):
    os.system("git checkout -b " + BRANCH_PRJ)
    os.system("git pull -v " + REMOTE_NAME + " " + BRANCH_DEP)
    os.system("git push -v " + REMOTE_NAME + " " + BRANCH_PRJ)
  if (COMMAND == "delete"):
    os.system("git branch -d " + BRANCH_PRJ)
    os.system("git push " + REMOTE_NAME +  " -d " + BRANCH_PRJ)
  if (COMMAND == "delete-remote"):
    os.system("git push " + REMOTE_NAME +  " -d " + BRANCH_PRJ)
  if (COMMAND == "push"):
    os.system("git checkout " + BRANCH_PRJ)
    os.system("git push -v " + REMOTE_NAME +  " " + BRANCH_PRJ)
  if (COMMAND == "update"):
    os.system("git checkout " + BRANCH_PRJ)
    os.system("git config pull.rebase false")
    os.system("git pull -v " + REMOTE_NAME + " " + BRANCH_PRJ)
    os.system("git pull -v " + REMOTE_NAME + " " + BRANCH_DEP)
    os.system("git submodule init")
    os.system("git submodule update")


