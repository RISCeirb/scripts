PRJ_PATH=`pwd`
BRANCH_PRJ=$1
SLEEP_SEC=0
if [ $# -ge 2 ]
then
  SLEEP_SEC=$2
fi
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/common
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/core/aubrac
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/core/salers
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/core/abondance
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/mem/hay
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/io
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/pltf/estive
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/lib-herd
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/bench-isa
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/bare
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/examples
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/embench-iot
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/secbench-time
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/secbench-power
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/scripts
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

cd ${PRJ_PATH}