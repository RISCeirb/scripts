#!/bin/bash

# ******************************
#           ARGUMENTS
# ******************************
HW_CFG=$1
SW_CFG=$2
PRJ_DIR=$3

# ******************************
#           VARIABLES
# ******************************
SIM_DIR=${PRJ_DIR}/sim/${HW_CFG}
LOG_DIR=${SIM_DIR}/log
VCD_DIR=${SIM_DIR}/vcd
HEX_DIR=${PRJ_DIR}/sw/bench-time/hex/${HW_CFG}_${SW_CFG}
TIME_ARRAY_TEST=" l1d \
									l1i \
									l2 \
									btb \
									bht \
									pftchi \
									pftchd \
									trans_btb_l1d \
									trans_bht_l1d \
									trans_rsb_l1d"
TIME_LINE_TEST=" 	rsb"

# ******************************
#           RUN TESTS
# ******************************
for test in ${TIME_ARRAY_TEST}
do
  ${SIM_DIR}/${HW_CFG} --name ${test} --mode csv --hpc --boot ${HEX_DIR}/${test}.boot8.hex --irom ${HEX_DIR}/${test}.irom8.hex --csv ${LOG_DIR}/${test}_${SW_CFG}.csv --vcd ${VCD_DIR}/${test}_${SW_CFG}.vcd; \
	python3 scripts/bench-time/csv_display.py array ${LOG_DIR}/${test}_${SW_CFG}.csv ${LOG_DIR}/${test}_${SW_CFG}.png
done

for test in ${TIME_LINE_TEST}
do
  ${SIM_DIR}/${HW_CFG} --name ${test} --mode csv --hpc --boot ${HEX_DIR}/${test}.boot8.hex --irom ${HEX_DIR}/${test}.irom8.hex --csv ${LOG_DIR}/${test}_${SW_CFG}.csv --vcd ${VCD_DIR}/${test}_${SW_CFG}.vcd; \
	python3 scripts/bench-time/csv_display.py line ${LOG_DIR}/${test}_${SW_CFG}.csv ${LOG_DIR}/${test}_${SW_CFG}.png
done