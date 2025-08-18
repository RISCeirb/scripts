###
 # File: transfer.py                                                           #
 # Created Date: 2024-11-13 09:29:59 am                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2025-03-06 01:14:51 pm                                       #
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


parser = argparse.ArgumentParser(description="HerdWare transfer manager")

parser.add_argument("-u", "--URL", help="Remote URL", default="git@gitlab.com:herd-ware")

ARGS = parser.parse_args()
PRJ_DIR = os.getcwd()


if (len(sys.argv) > 1):
  ARGS.URL=sys.argv[1]

submodules = [
  #Path                   Git
  ["hw/common",           "hw/common"           ],
  ["hw/core/betizu",      "hw/core-betizu"      ],
  ["hw/core/aubrac",      "hw/core-aubrac"      ],
  ["hw/core/salers",      "hw/core-salers"      ],
  ["hw/mem/corn",         "hw/mem-corn"         ],
  ["hw/mem/hay",          "hw/mem-hay"          ],
  ["hw/io",               "hw/io"               ],
  ["hw/pltf/estive",      "hw/pltf-estive"      ],
  ["sw/HAL",              "sw/hal"              ],
  ["sw/bench-isa",        "sw/bench-isa"        ],
  ["sw/bare",             "sw/bare"             ],
  ["sw/examples",         "sw/examples"         ],
  ["sw/embench-iot",      "sw/embench-iot"      ],
  ["sw/secbench/time",    "sw/secbench/time"    ],
  ["sw/secbench/power",   "sw/secbench/power"   ],
  ["scripts",             "scripts"             ]
]

for sub in submodules:
  print("Move in: " + sub[0])
  os.system("git submodule set-url " + sub[0] + " " + ARGS.URL + "/" + sub[1] + ".git")
