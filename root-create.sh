BRANCH_PRJ=riscv-psc
BRANCH_DEP=riscv-fpga
PRJ_DIR=`pwd`

git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}
git submodule update

sleep 4s
cd ${PRJ_DIR}/hw/common
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/hw/core/aubrac
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/hw/core/salers
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/hw/core/abondance
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/hw/mem/hay
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/hw/io
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/hw/pltf/estive
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/sw/bench-isa
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/sw/bench-time
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/sw/bench-power
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/sw/lib-herd
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/sw/bare
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/sw/embench-iot
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

sleep 4s
cd ${PRJ_DIR}/scripts
git checkout -b ${BRANCH_PRJ}
git pull origin ${BRANCH_DEP}
git push origin ${BRANCH_PRJ}

cd ${PRJ_DIR}