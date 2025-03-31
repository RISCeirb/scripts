TOOLS_PATH=/opt
SETUP_PATH=`pwd`

# Update PATH
export PATH=${PATH}:${TOOLS_PATH}/sbt/1.9.7/bin
export PATH=${PATH}:${TOOLS_PATH}/verilator/bin
export PATH=${PATH}:${TOOLS_PATH}/riscv-gnu-toolchain/build/bin
export PATH=${PATH}:${TOOLS_PATH}/xilinx/Vivado/2024.1/bin

# Verialtor root
export VERILATOR_ROOT=${TOOLS_PATH}/verilator

# HerdWare variables
export HERD_TOOLCHAIN=riscv64-unknown-elf
export HERD_SCRIPTS=${SETUP_PATH}/scripts

# Python environment
export PATH=${PATH}:~/.pyenv/bin
export PATH=${PATH}:~/.pyenv/shims
eval "$(pyenv init -)"
eval "$(pyenv virtualenv-init -)"
pyenv activate herd