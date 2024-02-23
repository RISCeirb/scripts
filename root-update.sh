BRANCH_PRJ=riscv-priv
BRANCH_DEP=riscv
PRJ_DIR=`pwd`

git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git submodule update

cd ${PRJ_DIR}/hw/common
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/hw/core/aubrac
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/hw/core/salers
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/hw/core/abondance
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/hw/mem/hay
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/hw/io
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/hw/pltf/estive
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/sw/bench-isa
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/sw/bench-time
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/sw/bench-power
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/sw/lib-herd
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/sw/bare
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/sw/embench-iot
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}/scripts
git checkout ${BRANCH_PRJ}
git pull origin ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}

cd ${PRJ_DIR}