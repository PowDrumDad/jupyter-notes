# Troubleshooting Guide - Code & Cuisine Tutorial

This guide helps you solve common problems when setting up or running the Code & Cuisine tutorial series.

---

## 📋 Table of Contents

1. [Installation Issues](#installation-issues)
2. [Launcher Problems](#launcher-problems)
3. [Notebook Errors](#notebook-errors)
4. [Package/Import Errors](#packageimport-errors)
5. [State Management Issues](#state-management-issues)
6. [Performance Problems](#performance-problems)
7. [Platform-Specific Issues](#platform-specific-issues)
8. [Still Stuck?](#still-stuck)

---

## Installation Issues

### Problem: Python not found

**Symptoms:**
```
'python' is not recognized as an internal or external command
```

**Solutions:**

**Windows:**
```cmd
# Try these alternatives:
python3 --version
py --version
py -3 --version

# If none work, reinstall Python and CHECK "Add to PATH"
# Download from: https://www.python.org/downloads/
```

**Mac/Linux:**
```bash
# Use python3 explicitly
python3 --version

# Create alias (add to ~/.bashrc or ~/.zshrc)
alias python=python3
alias pip=pip3
```

### Problem: pip not found

**Symptoms:**
```
pip: command not found
```

**Solutions:**
```bash
# Use python -m pip instead
python -m pip --version
python -m pip install -r requirements.txt

# Or reinstall pip
python -m ensurepip --upgrade
```

### Problem: Permission denied (Mac/Linux)

**Symptoms:**
```
Permission denied: '/usr/local/lib/python3.x/...'
```

**Solution:**
```bash
# DON'T use sudo!
# Instead, use virtual environment:
python3 -m venv .venv
source .venv/bin/activate
pip install -r code-cuisine-tutorial/requirements.txt
```

### Problem: Virtual environment won't activate (Windows PowerShell)

**Symptoms:**
```
cannot be loaded because running scripts is disabled
```

**Solution:**
```powershell
# Run as Administrator or set policy for current user:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try again:
.\.venv\Scripts\Activate.ps1
```

### Problem: Requirements installation fails

**Symptoms:**
```
ERROR: Could not find a version that satisfies the requirement...
```

**Solutions:**

**Option 1: Update pip**
```bash
python -m pip install --upgrade pip
pip install -r code-cuisine-tutorial/requirements.txt
```

**Option 2: Install packages individually**
```bash
pip install jupyter
pip install pandas
pip install matplotlib
pip install seaborn
pip install scikit-learn
pip install statsmodels
pip install voila
```

**Option 3: Use specific versions**
```bash
pip install jupyter==1.0.0 pandas==2.0.0
# (Check requirements.txt for exact versions)
```

---

## Launcher Problems

### Problem: Launcher doesn't start

**Windows (.bat file):**
```cmd
# Run directly with python:
python -c "import sys; print(sys.executable)"

# Check if .venv exists:
dir .venv\Scripts\

# Run voila directly:
.\.venv\Scripts\voila code-cuisine-tutorial\episodes\01_*.ipynb
```

**Mac/Linux (.sh file):**
```bash
# Make executable:
chmod +x launch_tutorial.sh

# Check for errors:
bash -x launch_tutorial.sh

# Run voila directly:
source .venv/bin/activate
voila code-cuisine-tutorial/episodes/01_*.ipynb
```

### Problem: Browser doesn't open automatically

**Solution:**
```bash
# Manually open your browser and go to:
http://localhost:8866

# Or specify port:
voila episodes/01_*.ipynb --port=8888
```

### Problem: Port already in use

**Symptoms:**
```
OSError: [Errno 98] Address already in use
```

**Windows Solution:**
```cmd
# Find process using port 8866:
netstat -ano | findstr :8866

# Kill it (replace PID with actual number):
taskkill /PID <PID> /F

# Or use different port:
voila episodes\01_*.ipynb --port=8888
```

**Mac/Linux Solution:**
```bash
# Find and kill process:
lsof -ti:8866 | xargs kill -9

# Or use different port:
voila episodes/01_*.ipynb --port=8888
```

### Problem: Episode not found

**Symptoms:**
```
No such file or directory: '01_*.ipynb'
```

**Solution:**
```bash
# Check you're in the right directory:
pwd  # Should end in Jupyter-note

# List episodes:
ls code-cuisine-tutorial/episodes/

# Use full path:
voila code-cuisine-tutorial/episodes/01_mayas_digital_kitchen_setup.ipynb
```

---

## Notebook Errors

### Problem: Kernel keeps restarting

**Symptoms:**
- Notebook kernel restarts repeatedly
- "Kernel died" message

**Solutions:**

**1. Memory issue:**
```bash
# Check available RAM
# Close other applications
# Try smaller dataset
```

**2. Package conflict:**
```bash
# Reinstall packages:
pip uninstall pandas matplotlib seaborn
pip install pandas matplotlib seaborn
```

**3. Jupyter kernel issue:**
```bash
# Reinstall kernel:
pip install --upgrade ipykernel
python -m ipykernel install --user
```

### Problem: Cell won't execute

**Symptoms:**
- Cell shows [*] forever
- No output appears

**Solutions:**
```python
# 1. Interrupt kernel: Press 'I' twice
# 2. Restart kernel: Press '0' twice
# 3. Check for infinite loops in your code
# 4. Try running cell again
```

### Problem: Module not found

**Symptoms:**
```python
ModuleNotFoundError: No module named 'pandas'
```

**Solutions:**
```bash
# 1. Verify virtual environment is activated
# You should see (.venv) in prompt

# 2. Install missing package:
pip install pandas

# 3. Restart kernel in notebook
```

### Problem: Widget doesn't display

**Symptoms:**
- Interactive widgets show as text
- Sliders/buttons don't appear

**Solution:**
```bash
# Install and enable widgets:
pip install ipywidgets
jupyter nbextension enable --py widgetsnbextension
jupyter labextension install @jupyter-widgets/jupyterlab-manager

# Restart Jupyter
```

---

## Package/Import Errors

### Problem: Import fails despite installation

**Solution:**
```bash
# Check which Python interpreter:
which python  # Mac/Linux
where python  # Windows

# Verify package location:
pip show pandas

# Ensure virtual environment is activated:
# Prompt should show (.venv)
```

### Problem: Version conflicts

**Symptoms:**
```
ERROR: package-name X.X requires other-package>=Y.Y
```

**Solution:**
```bash
# Option 1: Let pip resolve:
pip install -r code-cuisine-tutorial/requirements.txt --upgrade

# Option 2: Install specific versions:
pip install pandas==2.0.0 numpy==1.24.0

# Option 3: Fresh start:
deactivate
rm -rf .venv
python -m venv .venv
source .venv/bin/activate
pip install -r code-cuisine-tutorial/requirements.txt
```

### Problem: NumPy/Pandas C extension errors

**Symptoms:**
```
ImportError: DLL load failed while importing...
```

**Windows Solution:**
```cmd
# Install Visual C++ Redistributable:
# Download from Microsoft:
# https://aka.ms/vs/17/release/vc_redist.x64.exe
```

**Mac Solution:**
```bash
# Install Xcode Command Line Tools:
xcode-select --install
```

---

## State Management Issues

### Problem: Progress doesn't save

**Symptoms:**
- XP/achievements reset each session
- Episodes show as incomplete

**Check:**
```bash
# 1. Look for player_state.json:
ls code-cuisine-tutorial/data/

# 2. Check file contents:
cat code-cuisine-tutorial/data/player_state.json

# 3. Check permissions:
ls -la code-cuisine-tutorial/data/  # Mac/Linux
```

**Solution:**
```bash
# Create data directory if missing:
mkdir -p code-cuisine-tutorial/data

# Check write permissions:
# File should be writable by your user
```

### Problem: State file corrupted

**Symptoms:**
```
JSONDecodeError: Expecting value: line 1 column 1
```

**Solution:**
```bash
# Backup current file:
cp code-cuisine-tutorial/data/player_state.json player_state.backup

# Delete corrupted file:
rm code-cuisine-tutorial/data/player_state.json

# Restart episode - new state will be created
```

### Problem: Can't access state from different episodes

**Cause:** State file must be in `code-cuisine-tutorial/data/`

**Solution:**
```bash
# Ensure data directory exists:
mkdir -p code-cuisine-tutorial/data

# Run test to verify:
python test_tutorial.py
```

---

## Performance Problems

### Problem: Notebook is slow

**Solutions:**

**1. Reduce plot size:**
```python
# Instead of:
plt.figure(figsize=(20, 15))

# Use:
plt.figure(figsize=(10, 6))
```

**2. Limit data size:**
```python
# Use .head() for testing:
df.head(100)  # Instead of entire dataset
```

**3. Clear output:**
```python
# In Jupyter:
# Cell > All Output > Clear
```

**4. Restart kernel:**
```python
# Kernel > Restart & Clear Output
```

### Problem: Out of memory

**Symptoms:**
```
MemoryError
Kernel died
```

**Solutions:**
```python
# 1. Clear unused variables:
del large_dataframe
import gc; gc.collect()

# 2. Use smaller data subsets
# 3. Close other applications
# 4. Restart kernel
```

---

## Platform-Specific Issues

### Windows-Specific

**Problem: Backslash in paths**
```python
# Use raw strings or forward slashes:
path = r"C:\Users\Name\Documents"
# Or:
path = "C:/Users/Name/Documents"
```

**Problem: Encoding errors**
```python
# Specify encoding:
pd.read_csv('file.csv', encoding='utf-8')
```

### Mac-Specific

**Problem: matplotlib backend error**
```python
# Add to first cell:
import matplotlib
matplotlib.use('TkAgg')  # or 'Agg'
import matplotlib.pyplot as plt
```

**Problem: Permission denied on /usr/local**
```bash
# Don't use sudo
# Use virtual environment (see above)
```

### Linux-Specific

**Problem: Missing dependencies**
```bash
# Install system packages:
sudo apt install python3-dev python3-pip
sudo apt install build-essential
```

**Problem: Display issues with Voila**
```bash
# Set display variable:
export DISPLAY=:0
```

---

## Still Stuck?

### Before Asking for Help

**Collect this information:**

1. **System info:**
```bash
python --version
pip --version
uname -a  # Mac/Linux
systeminfo  # Windows
```

2. **Package versions:**
```bash
pip list
```

3. **Error message:**
- Copy the FULL error message
- Include traceback

4. **What you tried:**
- List the solutions you've attempted
- Show the commands you ran

### Where to Get Help

1. **Check existing issues** - Someone may have had the same problem
2. **Search this file** - Use Ctrl+F / Cmd+F
3. **Run diagnostics:**
```bash
python test_tutorial.py
```

4. **Open a new issue** with:
- Clear title
- System information
- Full error message
- Steps to reproduce
- What you've tried

### Emergency Workaround

If nothing works, try **Google Colab** (cloud-based):

1. Upload notebooks to Google Drive
2. Open with Google Colab
3. Install requirements:
```python
!pip install -r requirements.txt
```

**Note:** State management won't persist in Colab.

---

## Quick Reference

### Most Common Issues

| Problem | Quick Fix |
|---------|-----------|
| Python not found | Use `python3` or `py` |
| Permission denied | Use virtual environment |
| Module not found | Activate `.venv`, then `pip install` |
| Port in use | Use `--port=8888` |
| Kernel dead | Restart kernel |
| State not saving | Check `data/` folder exists |
| Browser won't open | Go to `http://localhost:8866` manually |

### Useful Commands

```bash
# Test everything:
python test_tutorial.py

# Check Python:
python --version

# Check packages:
pip list | grep pandas

# Activate venv:
source .venv/bin/activate  # Mac/Linux
.\.venv\Scripts\activate    # Windows

# Launch specific episode:
voila code-cuisine-tutorial/episodes/01_*.ipynb

# Kill stuck process:
pkill -f voila  # Mac/Linux
taskkill /IM python.exe /F  # Windows
```

---

**Still having trouble?** Open an issue on GitHub with the diagnostic information above.

**Found a solution not listed here?** Please contribute by opening a PR!

---

*Last Updated: December 2025*  
*Version: 2.0*
