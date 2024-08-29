PRJ_PATH=`pwd`
BRANCH_PRJ=$1
BRANCH_DEP=$2
SLEEP_SEC=0
if [ $# -ge 3 ]
then
  SLEEP_SEC=$3
fi

git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}
git submodule update

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/common
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/core/aubrac
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/core/salers
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/core/abondance
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/mem/hay
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/io
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/pltf/estive
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/lib-herd
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/bench-isa
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/bare
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/examples
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/embench-iot
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/secbench-time
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/secbench-power
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/scripts
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

cd ${PRJ_PATH}