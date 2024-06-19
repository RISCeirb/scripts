PRJ_DIR=`pwd`
TOOLS_DIR=${PRJ_DIR}/tools

# SBT
export SBT_PATH=${TOOLS_DIR}/sbt/bin

# Firtool
export FIRTOOL_PATH=${TOOLS_DIR}/firtool/bin

# GtkWave
export GTKWAVE_PATH=${TOOLS_DIR}/gtkwave/bin

# Verilator
export VERILATOR_PATH=${TOOLS_DIR}/verilator/bin
export VERILATOR_ROOT=${VERILATOR_PATH}

# RISC-V Toolchain
# export RISCV_TOOLCHAIN_PATH=${TOOLS_DIR}/riscv-gnu-toolchain/build/bin

# HerdWare Toolchain
export HERD_TOOLCHAIN_PATH=${TOOLS_DIR}/toolchain-man/build/custom/bin

# HerdWare variables
export HERD_SCRIPTS=${PRJ_DIR}/scripts
export TOOLCHAIN_MAIN=riscv64-unknown-elf

# Add to PATH
export PATH=${PATH}:${SBT_PATH}
export PATH=${PATH}:${FIRTOOL_PATH}
export PATH=${PATH}:${GTKWAVE_PATH}
export PATH=${PATH}:${VERILATOR_PATH}
export PATH=${PATH}:${RISCV_TOOLCHAIN_PATH}
export PATH=${PATH}:${HERD_TOOLCHAIN_PATH}