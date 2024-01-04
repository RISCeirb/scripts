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
LOG_DIR=${SIM_DIR}/log/bench-power_${SW_CFG}
VCD_DIR=${SIM_DIR}/vcd
HEX_DIR=${PRJ_DIR}/sw/bench-power/hex/${HW_CFG}_${SW_CFG}
POWER_TEST="chain"

# ******************************
#           RUN TESTS
# ******************************
${SIM_DIR}/${HW_CFG} --name ${POWER_TEST} --mode exec --hpc --boot ${HEX_DIR}/${POWER_TEST}.boot8.hex --irom ${HEX_DIR}/${POWER_TEST}.irom8.hex --vcd ${VCD_DIR}/${POWER_TEST}_${SW_CFG}.vcd
mkdir -p ${LOG_DIR}
python3 scripts/bench-power/vcd_analysis.py ${VCD_DIR}/${POWER_TEST}_${SW_CFG}.vcd ${LOG_DIR}/ | tee -a ${LOG_DIR}/bench-power.log

