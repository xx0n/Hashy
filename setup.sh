sudo apt install python3 python3-pip python3-venv -y
python3 -m venv pyVirtual
source pyVirtual/bin/activate
pip install pyfiglet && pip install rich
python hashy.py
