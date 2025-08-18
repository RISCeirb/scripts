###
 # File: remote.py                                                             #
 # Created Date: 2024-11-13 09:29:59 am                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2025-03-06 01:14:40 pm                                       #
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


parser = argparse.ArgumentParser(description="HerdWare remote manager")

parser.add_argument("-c", "--CMD", help="Command", default="set-url")
parser.add_argument("-r", "--REMOTE", help="Remote", default="gitlab")
parser.add_argument("-u", "--URL", help="Remote URL", default="git@gitlab.com:herd-ware")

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
  if (ARGS.CMD == "add"):
    print("Move in: " + sub[0])
    os.chdir(PRJ_DIR + sub[0])
    os.system("git remote " + ARGS.CMD + " " + ARGS.REMOTE + " " + ARGS.URL + "/" + sub[1] + ".git")
  if (ARGS.CMD == "set-url"):
    print("Move in: " + sub[0])
    os.chdir(PRJ_DIR + sub[0])
    os.system("git remote " + ARGS.CMD + " " + ARGS.REMOTE + " " + ARGS.URL + "/" + sub[1] + ".git")
  if (ARGS.CMD == "remove"):
    print("Move in: " + sub[0])
    os.chdir(PRJ_DIR + sub[0])
    os.system("git remote " + ARGS.CMD + " " + ARGS.REMOTE)
  if (ARGS.CMD == "create"):
    os.system("mkdir -p " + PRJ_DIR + "/" + sub[1] + ".git")
    os.chdir(PRJ_DIR + "/" + sub[1] + ".git")
    os.system("git init --bare")