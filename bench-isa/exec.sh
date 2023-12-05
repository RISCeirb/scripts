#!/bin/bash

# ******************************
#           ARGUMENTS
# ******************************
HW_CFG=$1
PRJ_DIR=$2

# ******************************
#           VARIABLES
# ******************************
SIM_DIR=${PRJ_DIR}/sim/${HW_CFG}
HEX_DIR=${PRJ_DIR}/sw/bench-isa/hex

VCD_DIR=${SIM_DIR}/vcd
LOG_DIR=${SIM_DIR}/log
TST_DIR=${SIM_DIR}/tst

# ******************************
#           RUN TESTS
# ******************************
VERILATOR_RANDOM="+verilator+seed+${RANDOM} +verilator+rand+reset+2"

while IFS= read -r line
do
  test=`echo "$line" | awk '{print $1;}'`
  ninstret=`echo "$line" | awk '{print $2;}'`
  trigger=`echo "$line" | awk '{print $3;}'`
  ${SIM_DIR}/${HW_CFG} ${VERILATOR_RANDOM} --name ${test} --mode test --boot ${HEX_DIR}/${test}.boot8.hex --vcd ${VCD_DIR}/${test}.vcd --ntrigger ${trigger} --ninst ${ninstret} | tee -a ${LOG_DIR}/bench-isa.log
done < "${SIM_DIR}/bench-isa.tst"

