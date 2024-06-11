# ******************************
#            VARIABLE
# ******************************
TOOLS_PATH=$1
SETUP_PATH=$2
START_PATH=`pwd`

SBT_VERSION="1.8.0"
FIRTOOL_VERSION="1.58.0"
GTKWAVE_VERSION="3.3.117"
VERILATOR_VERSION="4.216"
RISCV_TOOLCHAIN=riscv64-unknown-elf
HERD_SCRIPTS=~/herd-ware/root/main/scripts

INSTALL_SBT=true
INSTALL_FIRTOOL=true
INSTALL_GTKWAVE_PACK=true
INSTALL_GTKWAVE_MAN=false
INSTALL_VERILATOR=true
INSTALL_RISCV_TOOL=false
INSTALL_HERD_TOOL=true

# ******************************
#             START
# ******************************
mkdir -p ${TOOLS_PATH}
cd ${TOOLS_PATH}

# Setup script
if (( $# > 1 )); then
  {
    echo "# Generated setup script."
    echo "# Must be sourced each time a terminal is opened."
    echo ""
  } > ${SETUP_PATH}/setup.sh
fi

# ******************************
#              SBT
# ******************************
if [ "${INSTALL_SBT}" = true ]; then 
  wget https://github.com/sbt/sbt/releases/download/v${SBT_VERSION}/sbt-${SBT_VERSION}.tgz
  tar -xvzf  sbt-${SBT_VERSION}.tgz
  rm -f sbt-${SBT_VERSION}.tgz

  # Setup script
  if (( $# > 1 )); then
    {
      echo "# SBT ${SBT_VERSION}"
      echo "export PATH=\${PATH}:${TOOLS_PATH}/sbt/bin"
      echo ""
    } >> ${SETUP_PATH}/setup.sh
  fi
fi

# ******************************
#            FIRTOOL
# ******************************
if [ "${INSTALL_FIRTOOL}" = true ]; then 
  wget https://github.com/llvm/circt/releases/download/firtool-${FIRTOOL_VERSION}/firrtl-bin-linux-x64.tar.gz
  tar -xvzf firrtl-bin-linux-x64.tar.gz
  mv firtool-${FIRTOOL_VERSION} firtool
  rm -f firrtl-bin-linux-x64.tar.gz

  # Setup script
  if (( $# > 1 )); then
    {
      echo "# Firtool ${FIRTOOL_VERSION}"
      echo "export PATH=\${PATH}:${TOOLS_PATH}/firtool/bin"
      echo ""
    } >> ${SETUP_PATH}/setup.sh
  fi
fi 

# ******************************
#       GTKWAVE: PACKAGE
# ******************************
if [ "${INSTALL_GTKWAVE_PACK}" = true ]; then 
  sudo apt-get install gtkwave
fi

# ******************************
#       GTKWAVE: MANUAL
# ******************************
# if [ "${INSTALL_GTKWAVE_MAN}" = true ]; then 
#   INSTALL GTKWAVE: SOURCE BUILD
#   sudo apt-get install libjudy-dev
#   sudo apt-get install libbz2-dev
#   sudo apt-get install liblzma-dev
#   sudo apt-get install libgconf2-dev
#   sudo apt-get install libgtk2.0-dev
#   sudo apt-get install tcl-dev
#   sudo apt-get install tk-dev
#   sudo apt-get install gperf
#   sudo apt-get install gtk2-engines-pixbuf
#   
#   wget https://gtkwave.sourceforge.net/gtkwave-${GTKWAVE_VERSION}.tar.gz
#   tar -xvzf gtkwave-${GTKWAVE_VERSION}.tar.gz
#   mv gtkwave-${GTKWAVE_VERSION} gtkwave
#   rm -f gtkwave-${GTKWAVE_VERSION}.tar.gz
# fi
# ******************************
#           VERILATOR
# ******************************
if [ "${INSTALL_VERILATOR}" = true ]; then 
  git clone https://github.com/verilator/verilator
  unset VERILATOR_ROOT
  cd verilator
  git pull         
  git checkout v${VERILATOR_VERSION}
  autoconf         
  ./configure      
  make -j `nproc`

  # Setup script
  if (( $# > 1 )); then
    {
      echo "# Verilator ${VERILATOR_VERSION}"
      echo "export PATH=\${PATH}:${TOOLS_PATH}/verilator/bin"
      echo ""
    } >> ${SETUP_PATH}/setup.sh
  fi

  cd .. 
fi

# ******************************
#        RISC-V TOOLCHAIN
# ******************************
if [ "${INSTALL_RISCV_TOOL}" = true ]; then 
  git clone https://github.com/riscv-collab/riscv-gnu-toolchain.git
  cd riscv-gnu-toolchain
  ./configure --prefix=${TOOLS_PATH}/riscv-gnu-toolchain/build --enable-multilib
  make

  # Setup script
  if (( $# > 1 )); then
    {
      echo "# RISC-V toolchain"
      echo "export PATH=\${PATH}:${TOOLS_PATH}/riscv-gnu-toolchain/build/bin"
      echo ""
    } >> ${SETUP_PATH}/setup.sh
  fi

  cd .. 
fi

# ******************************
#       HERDWARE TOOLCHAIN
# ******************************
if [ "${INSTALL_HERD_TOOL}" = true ]; then 
  git clone git@gitlab.com:herd-ware/toolchain-man.git
  cd toolchain-man
  git submodule update --init --recursive
  make custom

  # Setup script
  if (( $# > 1 )); then
    {
      echo "# HerdWare toolchain"
      echo "export PATH=\${PATH}:${TOOLS_PATH}/toolchain-man/build/custom/bin"
      echo ""
    } >> ${SETUP_PATH}/setup.sh
  fi

  cd .. 
fi

# ******************************
#              END
# ******************************
cd ${START_PATH} 

# Setup script
if (( $# > 1 )); then
  {
    echo "# Useful variables"
    echo "export RISCV_TOOLCHAIN=${RISCV_TOOLCHAIN}"
    echo "export HERD_SCRIPTS=${HERD_SCRIPTS}"
    echo ""
  } >> ${SETUP_PATH}/setup.sh
fi

