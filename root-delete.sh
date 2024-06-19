PRJ_DIR=`pwd`
BRANCH_PRJ=$1
SLEEP_SEC=0
if [ $# -ge 2 ]
then
  SLEEP_SEC=$2
fi
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/common
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/core/aubrac
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/core/salers
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/core/abondance
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/mem/hay
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/io
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/pltf/estive
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/lib-herd
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/bench-isa
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/bare
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/embench-iot
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/secbench-time
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/secbench-power
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/scripts
git branch -d ${BRANCH_PRJ}
git push origin -d ${BRANCH_PRJ}

cd ${PRJ_DIR}