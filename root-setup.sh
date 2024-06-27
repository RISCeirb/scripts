PRJ_PATH=`pwd`
TOOLS_PATH=${PRJ_PATH}/tools

# SBT
export SBT_PATH=${TOOLS_PATH}/sbt/bin

# Firtool
export FIRTOOL_PATH=${TOOLS_PATH}/firtool/bin

# GtkWave
export GTKWAVE_PATH=${TOOLS_PATH}/gtkwave/bin

# Verilator
export VERILATOR_PATH=${TOOLS_PATH}/verilator/bin
export VERILATOR_ROOT=${VERILATOR_PATH}

# RISC-V Toolchain
# export RISCV_TOOLCHAIN_PATH=${TOOLS_PATH}/riscv-gnu-toolchain/build/bin

# HerdWare Toolchain
export HERD_TOOLCHAIN_PATH=${TOOLS_PATH}/toolchain-man/build/custom/bin

# HerdWare variables
export HERD_SCRIPTS=${PRJ_PATH}/scripts
export TOOLCHAIN_MAIN=riscv64-unknown-elf

# Add to PATH
export PATH=${PATH}:${SBT_PATH}
export PATH=${PATH}:${FIRTOOL_PATH}
export PATH=${PATH}:${GTKWAVE_PATH}
export PATH=${PATH}:${VERILATOR_PATH}
export PATH=${PATH}:${RISCV_TOOLCHAIN_PATH}
export PATH=${PATH}:${HERD_TOOLCHAIN_PATH}