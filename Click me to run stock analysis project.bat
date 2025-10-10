@echo off
echo Checking NumPy...
pip install numpy
echo NumPy installation complete.
echo Checking Matplotlib...
python -m pip install -U pip
python -m pip install -U matplotlib
echo Matplotlib installation complete.
cd scripts
python main.py
pause