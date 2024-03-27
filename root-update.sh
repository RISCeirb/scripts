BRANCH_PRJ=riscv-fpga
BRANCH_DEP=riscv-priv
PRJ_DIR=`pwd`

git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}
git submodule update

sleep 4s
cd ${PRJ_DIR}/hw/common
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep 4s
cd ${PRJ_DIR}/hw/core/aubrac
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep 4s
cd ${PRJ_DIR}/hw/core/salers
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep 4s
cd ${PRJ_DIR}/hw/core/abondance
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep 4s
cd ${PRJ_DIR}/hw/mem/hay
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep 4s
cd ${PRJ_DIR}/hw/io
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep 4s
cd ${PRJ_DIR}/hw/pltf/estive
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep 4s
cd ${PRJ_DIR}/sw/bench-isa
<<<<<<< HEAD
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}
=======
git checkout ${BRANCH_DEP}
git pull origin ${BRANCH_DEP}
>>>>>>> 04f7a61db48f6b593c7a1a9ed2195120d23155d7

sleep 4s
cd ${PRJ_DIR}/sw/bench-time
<<<<<<< HEAD
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}
=======
git checkout ${BRANCH_DEP}
git pull origin ${BRANCH_DEP}
>>>>>>> 04f7a61db48f6b593c7a1a9ed2195120d23155d7

sleep 4s
cd ${PRJ_DIR}/sw/bench-power
<<<<<<< HEAD
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}
=======
git checkout ${BRANCH_DEP}
git pull origin ${BRANCH_DEP}
>>>>>>> 04f7a61db48f6b593c7a1a9ed2195120d23155d7

sleep 4s
cd ${PRJ_DIR}/sw/lib-herd
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep 4s
cd ${PRJ_DIR}/sw/bare
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

sleep 4s
cd ${PRJ_DIR}/sw/embench-iot
<<<<<<< HEAD
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}
=======
git checkout ${BRANCH_DEP}
git pull origin ${BRANCH_DEP}
>>>>>>> 04f7a61db48f6b593c7a1a9ed2195120d23155d7

sleep 4s
cd ${PRJ_DIR}/scripts
git checkout ${BRANCH_PRJ}
git pull -v origin ${BRANCH_PRJ}
git pull -v origin ${BRANCH_DEP}

cd ${PRJ_DIR}