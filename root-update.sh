PRJ_PATH=`pwd`
BRANCH_PRJ=$1
BRANCH_DEP=$2
SLEEP_SEC=0
if [ $# -ge 3 ]
then
  SLEEP_SEC=$3
fi

git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}
git submodule init
git submodule update

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/common
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/core/aubrac
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/core/salers
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/core/abondance
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/mem/hay
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/io
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/hw/pltf/estive
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/lib-herd
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/bench-isa
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/bare
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/examples
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/embench-iot
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/secbench-time
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/sw/secbench-power
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep ${SLEEP_SEC}s
cd ${PRJ_PATH}/scripts
git checkout ${BRANCH_PRJ}
git config pull.rebase false
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

cd ${PRJ_PATH}