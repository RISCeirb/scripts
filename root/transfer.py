###
 # File: transfer.py                                                           #
 # Created Date: 2024-11-13 09:29:59 am                                        #
 # Author: Mathieu Escouteloup                                                 #
 # -----                                                                       #
 # Last Modified: 2024-12-04 11:02:13 am                                       #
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


PRJ_DIR = os.getcwd()
REMOTE_LINK="git@gitlab.com:herd-ware"

if (len(sys.argv) > 1):
  REMOTE_LINK=sys.argv[1]

submodules = [
  #Path                   Git
  ["hw/common",           "hw/common"           ],
  ["hw/core/betizu",      "hw/core-betizu"      ],
  ["hw/core/aubrac",      "hw/core-aubrac"      ],
  ["hw/core/salers",      "hw/core-salers"      ],
  ["hw/mem/hay",          "hw/mem-hay"          ],
  ["hw/io",               "hw/io"               ],
  ["hw/pltf/estive",      "hw/pltf-estive"      ],
  ["sw/lib-herd",         "sw/lib-herd"         ],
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
  os.system("git submodule set-url " + sub[0] + " " + REMOTE_LINK + "/" + sub[1] + ".git")
