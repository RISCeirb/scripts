curl https://pyenv.run | bash

echo 'export PATH="~/.pyenv/bin:$PATH"' >> ~/.bashrc
echo 'export PATH="~/.pyenv/shims:$PATH"' >> ~/.bashrc
echo 'eval "$(pyenv init -)"' >> ~/.bashrc
echo 'eval "$(pyenv virtualenv-init -)"' >> ~/.bashrc

pyenv install 3.12.3
pyenv virtualenv 3.12.3 herd
pyenv activate herd
python -m pip install -r scripts/pyenv/herd.txt 
