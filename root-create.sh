PRJ_DIR=`pwd`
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
cd ${PRJ_DIR}/hw/common
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/core/aubrac
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/core/salers
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/core/abondance
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/mem/hay
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/io
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/hw/pltf/estive
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/lib-herd
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/bench-isa
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/bare
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/embench-iot
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/secbench-time
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/sw/secbench-power
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep ${SLEEP_SEC}s
cd ${PRJ_DIR}/scripts
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

cd ${PRJ_DIR}