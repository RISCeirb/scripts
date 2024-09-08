PRJ_PATH=`pwd`
BRANCH_PRJ=$1
SLEEP_SEC=0
if [ $# -ge 2 ]
then
  SLEEP_SEC=$2
fi
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/common
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/core/aubrac
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/core/salers
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/core/abondance
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/mem/hay
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/io
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/pltf/estive
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/lib-herd
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/bench-isa
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/bare
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/examples
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/embench-iot
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/secbench-time
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/secbench-power
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/scripts
git checkout ${BRANCH_PRJ}
git push -v origin ${BRANCH_PRJ}

cd ${PRJ_PATH}