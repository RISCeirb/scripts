PRJ_DIR=`pwd`
BRANCH_PRJ=$1
SLEEP_SEC=0
if [ $# -ge 2 ]
then
  SLEEP_SEC=$2
fi
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/common
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/core/aubrac
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/core/salers
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/core/abondance
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/mem/hay
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/io
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/pltf/estive
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/lib-herd
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/bench-isa
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/bare
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/embench-iot
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/secbench-time
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/secbench-power
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/scripts
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

cd ${PRJ_DIR}