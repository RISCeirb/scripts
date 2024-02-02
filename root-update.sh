BRANCH=riscv-ooo
PRJ_DIR=`pwd`

git checkout ${BRANCH}
git pull origin ${BRANCH}
git submodule update

cd ${PRJ_DIR}/hw/common
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/hw/core/aubrac
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/hw/core/salers
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/hw/core/abondance
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/hw/mem/hay
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/hw/io
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/hw/pltf/estive
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/sw/bench-isa
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/sw/bench-time
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/sw/bench-power
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/sw/lib-herd
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/sw/bare
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/sw/embench-iot
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}/scripts
git checkout ${BRANCH}
git pull origin ${BRANCH}

cd ${PRJ_DIR}