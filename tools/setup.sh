TOOLS_PATH=/opt

# Update PATH
export PATH=${PATH}:${TOOLS_PATH}/sbt/1.9.7/bin
export PATH=${PATH}:${TOOLS_PATH}/verilator/bin
export PATH=${PATH}:${TOOLS_PATH}/riscv-gnu-toolchain/build/bin
export PATH=${PATH}:${TOOLS_PATH}/xilinx/Vivado/2024.1/bin

# Verialtor root
export VERILATOR_ROOT=${TOOLS_PATH}/verilator

# HerdWare variables
export HERD_TOOLCHAIN=riscv64-unknown-elf
export HERD_SCRIPTS=/home/user/herd-ware/scripts

# Python environment
export PATH=~/.pyenv/bin:\${PATH}
export PATH=~/.pyenv/shims:\${PATH}
eval "$(pyenv init -)"
eval "$(pyenv virtualenv-init -)"
pyenv activate herd