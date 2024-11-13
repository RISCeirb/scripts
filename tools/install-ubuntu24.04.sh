# ******************************
#            VARIABLE
# ******************************
TOOLS_PATH=$1
SETUP_PATH=$2
START_PATH=`pwd`

SBT_VERSION="1.9.7"
FIRTOOL_VERSION="1.62.0"
GTKWAVE_VERSION="3.3.117"
VERILATOR_VERSION="5.028"
RISCV_TOOLCHAIN=riscv64-unknown-elf
HERD_SCRIPTS=~/herd-ware/root/main/scripts

INSTALL_SBT=true
INSTALL_FIRTOOL=true
INSTALL_GTKWAVE_PACK=true
INSTALL_GTKWAVE_MAN=false
INSTALL_VERILATOR=true
INSTALL_RISCV_TOOL=false
INSTALL_TOOLMAN_RISCV=true
INSTALL_TOOLMAN_CUSTOM=true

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
  # Dependencies
  sudo apt-get install default-jre

  # Install
  mkdir -p sbt
  wget https://github.com/sbt/sbt/releases/download/v${SBT_VERSION}/sbt-${SBT_VERSION}.tgz
  mv sbt-${SBT_VERSION}.tgz sbt/
  cd sbt/
  tar -xvzf sbt-${SBT_VERSION}.tgz
  rm -f sbt-${SBT_VERSION}.tgz
  mv sbt ${SBT_VERSION}
  cd ..

  # Setup script
  if (( $# > 1 )); then
    {
      echo "# SBT ${SBT_VERSION}"
      echo "export PATH=\${PATH}:${TOOLS_PATH}/sbt/${SBT_VERSION}/bin"
      echo ""
    } >> ${SETUP_PATH}/setup.sh
  fi
fi

# ******************************
#            FIRTOOL
# ******************************
if [ "${INSTALL_FIRTOOL}" = true ]; then 
  # Install
  wget https://github.com/llvm/circt/releases/download/firtool-${FIRTOOL_VERSION}/firrtl-bin-linux-x64.tar.gz
  tar -xvzf firrtl-bin-linux-x64.tar.gz
  rm -f firrtl-bin-linux-x64.tar.gz
  mkdir -p firtool
  mv firtool-${FIRTOOL_VERSION} firtool/${FIRTOOL_VERSION}

  # Setup script
  if (( $# > 1 )); then
    {
      echo "# Firtool ${FIRTOOL_VERSION}"
      echo "export PATH=\${PATH}:${TOOLS_PATH}/firtool/${FIRTOOL_VERSION}/bin"
      echo ""
    } >> ${SETUP_PATH}/setup.sh
  fi
fi 

# ******************************
#       GTKWAVE: PACKAGE
# ******************************
if [ "${INSTALL_GTKWAVE_PACK}" = true ]; then 
  # Install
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
  # Dependencies
  sudo apt-get install git help2man perl python3 make
  sudo apt-get install g++ 
  sudo apt-get install libfl2 
  sudo apt-get install libfl-dev
  sudo apt-get install zlibc zlib1g zlib1g-dev
  sudo apt-get install ccache
  sudo apt-get install mold
  sudo apt-get install libgoogle-perftools-dev numactl
  sudo apt-get install perl-doc
  sudo apt-get install git autoconf flex bison

  # Install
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
      echo "export VERILATOR_ROOT=${TOOLS_PATH}/verilator"
      echo ""
    } >> ${SETUP_PATH}/setup.sh
  fi

  cd .. 
fi

# ******************************
#        RISC-V TOOLCHAIN
# ******************************
if [ "${INSTALL_RISCV_TOOL}" = true ]; then 
  # Dependencies
  sudo apt-get install autoconf automake autotools-dev curl python3 python3-pip libmpc-dev libmpfr-dev libgmp-dev gawk build-essential bison flex texinfo gperf libtool patchutils bc zlib1g-dev libexpat-dev ninja-build git cmake libglib2.0-dev libslirp-dev

  # Install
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
#    TOOLCHAIN MANAGER: RISCV
# ******************************
if [ "${INSTALL_TOOLMAN_RISCV}" = true ]; then 
  if [ ! -d "toolchain-man/" ]; then
    git clone git@gitlab.com:herd-ware/toolchain-man.git
  fi

  cd toolchain-man
  make riscv

  # Setup script
  if (( $# > 1 )); then
    {
      echo "# RISC-V toolchain with manager"
      echo "export PATH=\${PATH}:${TOOLS_PATH}/toolchain-man/build/custom/bin"
      echo ""
    } >> ${SETUP_PATH}/setup.sh
  fi

  cd .. 
fi

# ******************************
#   TOOLCHAIN MANAGER: CUSTOM
# ******************************
if [ "${INSTALL_TOOLMAN_CUSTOM}" = true ]; then 
  if [ ! -d "toolchain-man/" ]; then
    git clone git@gitlab.com:herd-ware/toolchain-man.git
  fi

  cd toolchain-man
  make custom

  # Setup script
  if (( $# > 1 )); then
    {
      echo "# Custom RISC-V toolchain with manager"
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

