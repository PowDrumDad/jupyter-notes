# Code & Cuisine Tutorial - Complete Setup Guide

**Welcome to your data science journey!** This guide will help you set up everything you need to start learning with Maya Rodriguez and her food truck adventure.

---

## 📋 Table of Contents

1. [System Requirements](#system-requirements)
2. [Quick Start (5 minutes)](#quick-start)
3. [Detailed Installation](#detailed-installation)
4. [Verification](#verification)
5. [Launching the Tutorial](#launching-the-tutorial)
6. [Alternative Methods](#alternative-methods)
7. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Minimum Requirements
- **Operating System:** Windows 10+, macOS 10.14+, or Linux (Ubuntu 20.04+)
- **RAM:** 4GB (8GB recommended)
- **Disk Space:** 500MB free space
- **Internet:** Required for initial setup only

### Software Requirements
- **Python:** 3.8 or newer (3.10 recommended)
- **pip:** Package installer (comes with Python)
- **Git:** (Optional) For cloning the repository

---

## Quick Start

**For experienced users who want to get started immediately:**

```bash
# 1. Clone or download the repository
git clone <repository-url>
cd Jupyter-note

# 2. Create and activate virtual environment
python -m venv .venv
# Windows:
.\.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r code-cuisine-tutorial\requirements.txt

# 4. Launch the tutorial
# Windows:
.\launch_tutorial.bat
# Mac/Linux:
chmod +x launch_tutorial.sh
./launch_tutorial.sh

# 5. Enter episode number (1-11) when prompted
```

**That's it!** Your browser should open with Episode 1. If you need more details, continue reading below.

---

## Detailed Installation

### Step 1: Install Python

#### Windows

**Option A: Microsoft Store (Easiest)**
1. Open Microsoft Store
2. Search for "Python 3.10"
3. Click "Get" or "Install"
4. Wait for installation to complete

**Option B: Python.org**
1. Visit [python.org/downloads](https://www.python.org/downloads/)
2. Click "Download Python 3.10.x"
3. Run the installer
4. ✅ **IMPORTANT:** Check "Add Python to PATH"
5. Click "Install Now"

**Verify Installation:**
```cmd
python --version
# Should show: Python 3.10.x
```

#### macOS

**Option A: Homebrew (Recommended)**
```bash
# Install Homebrew if you don't have it
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python@3.10

# Verify
python3 --version
```

**Option B: Python.org**
1. Visit [python.org/downloads](https://www.python.org/downloads/)
2. Download macOS installer
3. Run the .pkg file
4. Follow installation wizard

#### Linux (Ubuntu/Debian)

```bash
# Update package list
sudo apt update

# Install Python 3.10
sudo apt install python3.10 python3.10-venv python3-pip

# Verify
python3 --version
```

### Step 2: Download the Tutorial

#### Option A: Git Clone (Recommended)

```bash
# Navigate to where you want the tutorial
cd ~/Documents  # or wherever you prefer

# Clone the repository
git clone <repository-url>

# Navigate into it
cd Jupyter-note
```

#### Option B: Download ZIP

1. Click the green "Code" button on GitHub
2. Click "Download ZIP"
3. Extract to your desired location
4. Open terminal/command prompt in that folder

### Step 3: Create Virtual Environment

A virtual environment keeps your tutorial dependencies isolated.

```bash
# Create virtual environment
python -m venv .venv

# Activate it
# Windows (Command Prompt):
.\.venv\Scripts\activate.bat

# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1

# Mac/Linux:
source .venv/bin/activate

# You should see (.venv) in your prompt
```

**Note:** If you get an error on Windows PowerShell about execution policy:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 4: Install Dependencies

```bash
# Make sure virtual environment is activated (you should see (.venv))

# Install all required packages
pip install -r code-cuisine-tutorial\requirements.txt

# This will install:
# - jupyter
# - pandas
# - matplotlib
# - seaborn
# - scikit-learn
# - statsmodels
# - voila
# - and more...

# Installation takes 2-5 minutes
```

**Verify Installation:**
```bash
python -c "import pandas; import jupyter; print('✅ All packages installed!')"
```

### Step 5: Test the Setup

```bash
# Run the test suite
python test_tutorial.py

# You should see:
# ✅ ALL TESTS PASSED! Tutorial is ready.
```

---

## Verification

Let's make sure everything is working:

```bash
# 1. Check Python version
python --version
# Should be 3.8 or newer

# 2. Check virtual environment
# Your prompt should show (.venv)

# 3. Check key packages
python -c "import pandas, matplotlib, sklearn; print('✅ Ready to go!')"

# 4. Check file structure
ls code-cuisine-tutorial/episodes/
# Should see 11 .ipynb files

# 5. Run tests
python test_tutorial.py
# Should show 5/5 tests passed
```

---

## Launching the Tutorial

### Method 1: Using the Launcher (Recommended)

This is the **easiest way** for learners.

#### Windows:
```cmd
.\launch_tutorial.bat
```

#### Mac/Linux:
```bash
chmod +x launch_tutorial.sh
./launch_tutorial.sh
```

**Then:**
1. Enter the episode number (1-11)
2. Wait a few seconds
3. Your browser opens automatically!
4. Start learning! 🎉

### Method 2: Using Voila Directly

If you want to launch a specific episode:

```bash
# Activate virtual environment first
source .venv/bin/activate  # Mac/Linux
.\.venv\Scripts\activate    # Windows

# Launch specific episode
voila code-cuisine-tutorial/episodes/01_mayas_digital_kitchen_setup.ipynb

# Open browser to: http://localhost:8866
```

### Method 3: Using Jupyter Lab (For Developers)

If you want to see and edit the code:

```bash
# Activate virtual environment
source .venv/bin/activate  # Mac/Linux
.\.venv\Scripts\activate    # Windows

# Start Jupyter Lab
jupyter lab

# Navigate to: code-cuisine-tutorial/episodes/
# Open any .ipynb file
```

---

## Alternative Methods

### Using Anaconda

If you prefer Anaconda/Conda:

```bash
# Create conda environment
conda create -n code-cuisine python=3.10

# Activate it
conda activate code-cuisine

# Install from requirements
pip install -r code-cuisine-tutorial/requirements.txt

# Or install with conda
conda install jupyter pandas matplotlib seaborn scikit-learn statsmodels
pip install voila
```

### Using Docker (Advanced)

```dockerfile
# Dockerfile provided separately
docker build -t code-cuisine .
docker run -p 8888:8888 code-cuisine
```

### Using Google Colab (Cloud)

1. Upload notebooks to Google Drive
2. Open with Google Colab
3. Install requirements in first cell:
```python
!pip install -r requirements.txt
```

**Note:** State management won't persist in Colab.

---

## Troubleshooting

See [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) for detailed solutions.

### Quick Fixes

**Problem: `python: command not found`**
```bash
# Try python3 instead
python3 --version

# On Windows, try py
py --version
```

**Problem: `pip: command not found`**
```bash
# Try python -m pip
python -m pip --version
```

**Problem: Permission denied on Mac/Linux**
```bash
# Don't use sudo! Use virtual environment instead
python3 -m venv .venv
source .venv/bin/activate
pip install -r code-cuisine-tutorial/requirements.txt
```

**Problem: Virtual environment not activating**
```bash
# Windows PowerShell: Allow scripts
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Mac/Linux: Make script executable
chmod +x launch_tutorial.sh
```

**Problem: Browser doesn't open**
```bash
# Manually open: http://localhost:8866
# Or try different port:
voila episodes/01_*.ipynb --port=8867
```

**Problem: Port already in use**
```bash
# Kill existing process
# Windows:
netstat -ano | findstr :8866
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:8866 | xargs kill -9
```

---

## Next Steps

Once setup is complete:

1. ✅ **Start with Episode 1** - "Maya's Digital Kitchen Setup"
2. 📚 **Read the README** - Understand the tutorial structure
3. 🎯 **Follow the story** - Maya's journey is your learning path
4. 🏆 **Earn achievements** - Your progress is saved automatically
5. 💡 **Experiment** - Try modifying the code!

---

## Getting Help

- **Documentation:** Check [docs/](docs/) folder
- **Troubleshooting:** See [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)
- **Issues:** Open a GitHub issue
- **Community:** Join our discussions

---

## System-Specific Notes

### Windows Subsystem for Linux (WSL)

The tutorial works great in WSL2:

```bash
# In WSL terminal
cd /mnt/c/Users/YourName/Documents/
git clone <repo>
# Follow Linux instructions above
```

### Raspberry Pi

Should work on Pi 4 with 4GB+ RAM:

```bash
sudo apt install python3-dev python3-pip python3-venv
# Then follow standard Linux setup
```

### Cloud IDEs (Replit, Gitpod, etc.)

Most cloud IDEs work, but:
- State management may not persist
- Voila preview may require configuration
- Use Jupyter Lab mode instead

---

## Advanced Configuration

### Custom Port

```bash
voila episodes/01_*.ipynb --port=9999
```

### No Browser Auto-Open

```bash
voila episodes/01_*.ipynb --no-browser
```

### Custom Theme

```bash
voila episodes/01_*.ipynb --theme=dark
```

---

## Uninstallation

To remove everything:

```bash
# 1. Deactivate virtual environment
deactivate

# 2. Delete the folder
cd ..
rm -rf Jupyter-note  # Mac/Linux
rmdir /s Jupyter-note  # Windows

# 3. (Optional) Uninstall Python
# Use your system's software manager
```

---

**Ready to start?** Launch Episode 1 and begin your data science adventure! 🚀

**Questions?** Check [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) or open an issue.

---

*Last Updated: December 2025*  
*Version: 2.0*
