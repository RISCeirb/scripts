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
LOG_DIR=${SIM_DIR}/log
HEX_DIR=${PRJ_DIR}/sw/embench-iot/hex/${HW_CFG}
EMBENCH_TEST=" 	aha-mont64 \
								crc32 \
								cubic \
								edn \
								huffbench \
								matmult-int \
								md5sum \
								minver \
								nbody \
								nettle-aes \
								nettle-sha256 \
								nsichneu \
								picojpeg \
								primecount \
								qrduino \
								sglib-combined \
								slre \
								st \
								statemate \
								tarfind \
								ud \
								wikisort"

# ******************************
#           RUN TESTS
# ******************************
rm -f ${LOG_DIR}/embench-iot_${HW_CFG}.log
for test in ${EMBENCH_TEST}
do
   ${SIM_DIR}/${HW_CFG} --name ${test} --mode test --hpc --boot ${HEX_DIR}/${test}.boot8.hex --irom ${HEX_DIR}/${test}.irom8.hex | tee -a ${LOG_DIR}/embench-iot.log
done