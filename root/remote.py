###
 # File: remote.py                                                             #
 # Created Date: 2024-11-13 09:29:59 am                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2025-01-14 01:53:49 pm                                       #
 # Modified By: Mathieu Escouteloup                                            #
 # Email: mathieu.escouteloup@ims-bordeaux.com                                 #
 # -----                                                                       #
 # License: See LICENSE.md                                                     #
 # Copyright (c) 2024 - 2025 HerdWare                                          #
 # -----                                                                       #
 # Description:                                                                #
###


import os
import sys


PRJ_DIR = os.getcwd()
COMMAND="set-url"
REMOTE_NAME="gitlab"
REMOTE_LINK="git@gitlab.com:herd-ware"

if (len(sys.argv) > 1):
  COMMAND=sys.argv[1]
if (len(sys.argv) > 2):
  REMOTE_NAME=sys.argv[2]
if (len(sys.argv) > 3):
  REMOTE_LINK=sys.argv[3]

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
  if (COMMAND == "add"):
    print("Move in: " + sub[0])
    os.chdir(PRJ_DIR + sub[0])
    os.system("git remote " + COMMAND + " " + REMOTE_NAME + " " + REMOTE_LINK + "/" + sub[1] + ".git")
  if (COMMAND == "set-url"):
    print("Move in: " + sub[0])
    os.chdir(PRJ_DIR + sub[0])
    os.system("git remote " + COMMAND + " " + REMOTE_NAME + " " + REMOTE_LINK + "/" + sub[1] + ".git")
  if (COMMAND == "remove"):
    print("Move in: " + sub[0])
    os.chdir(PRJ_DIR + sub[0])
    os.system("git remote " + COMMAND + " " + REMOTE_NAME)
  if (COMMAND == "create"):
    os.system("mkdir -p " + PRJ_DIR + "/" + sub[1] + ".git")
    os.chdir(PRJ_DIR + "/" + sub[1] + ".git")
    os.system("git init --bare")