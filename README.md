# 🍽️ Code & Cuisine: Maya's Data-Driven Food Truck Adventure

## 🎮 A Gamified Jupyter Notebook Tutorial Series

Welcome to the most delicious way to learn data science! Join Maya Rodriguez on her journey from coding newbie to data science entrepreneur as she builds the ultimate food truck empire for the British Columbia film industry.

### 🌟 What You'll Learn

- **Jupyter Notebook Mastery**: From setup to production deployment
- **Python Programming**: Variables, functions, classes, and best practices
- **Data Analysis with Pandas**: Cleaning, manipulation, and analysis
- **Visualization with Matplotlib & Seaborn**: Beautiful, meaningful charts
- **Machine Learning Basics**: Predictions and pattern recognition
- **Real-World Applications**: Business intelligence and automation
- **Production Deployment**: GitHub integration and best practices

### 🎯 Series Structure

This tutorial series consists of 11 engaging episodes that progressively build your skills:

1. **🚀 Maya's Digital Kitchen Setup** - Environment setup and Jupyter basics
2. **🐍 Python Pantry Basics** - Programming fundamentals with food analogies
3. **🎯 The Great Data Hunt** - Pandas and data manipulation adventures
4. **📊 Visualization Vacation** - Creating beautiful charts and graphs
5. **🎪 Festival Analytics Fiesta** - Statistical analysis in action
6. **🔮 Machine Learning Magic Show** - Predictive analytics and AI
7. **🏙️ Expansion Empire Dashboard** - Interactive business intelligence
8. **🌐 API Adventure & Data Streaming** - Connecting to the digital world
9. **🚀 Automation Station** - Scaling operations with smart systems
10. **📈 Time Series & Forecasting** - Predict future trends and seasonality
11. **🏆 Data Science Championships** - Final challenge and open source showcase

### 👥 Meet the Characters

- **🌮 Maya Rodriguez**: Our entrepreneurial hero learning data science
- **🤖 DataBot**: AI companion providing hints and encouragement
- **👨‍💻 Carlos**: Maya's tech-savvy cousin and mentor
- **🚚 Sofia**: Friendly rival food truck owner

### 🎮 Gamification Features

- **🏆 Achievement Badges**: Unlock rewards as you progress
- **📊 Progress Tracking**: Visual dashboards showing your journey
- **💾 Persistent State Management**: Your XP and progress are saved automatically
- **🎯 Interactive Challenges**: Hands-on coding with immediate feedback
- **✅ Smart Quiz Validation**: Real code execution to check your answers
- **🔍 Data Detective Work**: Solve mysteries hidden in datasets
- **🏅 Skill Levels**: Progress from rookie to data science master

### 📂 Project Structure

```
code-cuisine-tutorial/
├── episodes/           # 11 interactive Jupyter notebooks
├── datasets/           # Sample data for BC film industry scenarios
├── src/                # Python modules and utilities
│   ├── state_manager.py      # Progress tracking system
│   ├── quiz_validator.py     # Interactive quiz validation
│   ├── plot_utils.py         # Reusable visualization functions
│   ├── data_generator.py     # Synthetic data generation
│   └── common_utils.py       # Shared utilities
├── data/               # State files and player progress
├── docs/               # Documentation and guides
│   ├── GLOSSARY.md           # Data science terminology
│   ├── PARAMETER_GUIDE.md    # Function parameter reference
│   └── TROUBLESHOOTING.md    # Problem-solving guide
├── assets/             # Images, videos, and multimedia content
└── README.md           # This file
```

### 🚀 Getting Started (Recommended)

The easiest way to run the tutorial is to use the launcher script. This will open each episode as a clean, interactive web application without showing the code.

#### Windows:
1.  Navigate to the `Jupyter-note` directory in your terminal.
2.  Run the launcher script: `.\launch_tutorial.bat`
3.  Enter the episode number (1-11) when prompted
4.  Your web browser will open with the interactive tutorial

#### Mac/Linux:
1.  Navigate to the `Jupyter-note` directory in your terminal.
2.  Make the script executable: `chmod +x launch_tutorial.sh`
3.  Run the launcher: `./launch_tutorial.sh`
4.  Enter the episode number (1-11) when prompted
5.  Your web browser will open with the interactive tutorial

**📚 Need detailed setup help?** See [SETUP_GUIDE.md](../SETUP_GUIDE.md) for complete installation instructions for all platforms.

**🔧 Having issues?** Check [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) for solutions to common problems.

### 👩‍💻 For Developers (Advanced)

If you want to see and edit the code inside the Jupyter Notebooks:

1.  **Clone or download this repository**
2.  **Install Python 3.8+** (Python 3.10 recommended)
3.  **Create virtual environment**: `python -m venv .venv`
4.  **Activate virtual environment**:
    - Windows: `.\.venv\Scripts\activate`
    - Mac/Linux: `source .venv/bin/activate`
5.  **Install required packages**: `pip install -r requirements.txt`
6.  **Start with Episode 1**: Open `episodes/01_mayas_digital_kitchen_setup.ipynb` in Jupyter Lab or VS Code
7.  **Follow Maya's adventure** through all 11 episodes!

**💡 Pro Tip:** Run `python test_tutorial.py` to verify everything is set up correctly.

### 🤖 Headless (Automated) Execution

For automated execution of the data processing pipeline without the interactive notebook interface, you can use the `headless_runner.py` script. This script is ideal for scheduling regular report generation.

1.  **Ensure your environment is set up** by following the "For Developers (Advanced)" instructions.
2.  **Run the script from the project root directory (`Jupyter-note`)**:
    ```bash
    .\.venv\Scripts\python.exe code-cuisine-tutorial\src\headless_runner.py
    ```
3.  The script will run the entire data pipeline and save a new report in the `code-cuisine-tutorial/reports` directory.

### 🎯 Learning Objectives

By the end of this series, you'll have:

- ✅ Built a complete food truck management system
- ✅ Mastered Jupyter Notebook for data science
- ✅ Gained confidence in Python programming
- ✅ Analyzed real-world datasets with Pandas
- ✅ Created beautiful data visualizations with Matplotlib and Seaborn
- ✅ Applied machine learning to business problems
- ✅ Performed time series forecasting
- ✅ Developed production-ready code with reusable modules
- ✅ Understood statistical concepts in practical contexts
- ✅ Connected with the broader data science community

### 🌟 Special Features

- **Real-World Context**: BC film industry catering scenarios
- **Progressive Difficulty**: Beginner to intermediate level
- **Interactive Quizzes**: Test your knowledge with fun challenges powered by real code execution
- **Comprehensive Documentation**: 
  - [50+ term glossary](docs/GLOSSARY.md) explaining data science terminology
  - [Complete parameter guide](docs/PARAMETER_GUIDE.md) for all functions used
  - [Troubleshooting guide](docs/TROUBLESHOOTING.md) for common issues
- **State Management**: Your progress, XP, and achievements are saved automatically
- **Reusable Utilities**: 60+ helper functions in `src/` for real-world applications
- **Cross-Platform Support**: Works on Windows, Mac, and Linux
- **Community Focus**: Opportunities to share and collaborate

### 🤝 Contributing

This is an open source educational project! We welcome:

- Bug reports and fixes
- New exercise ideas
- Additional datasets
- Translations
- Community feedback
- Documentation improvements
- Educational content enhancements

See [CONTRIBUTING.md](../CONTRIBUTING.md) for detailed guidelines and our [Code of Conduct](../CODE_OF_CONDUCT.md).

### 📜 License

This educational content is released under [MIT License](../LICENSE). Feel free to use, modify, and share!

### 🧪 Testing

A comprehensive test suite ensures everything works correctly:

```bash
# Run all tests
python test_tutorial.py

# Expected output: 5/5 tests passing
```

Tests validate:
- State management functionality
- Episode file existence and structure
- Quiz validation system
- Utility module integrity
- Cross-platform compatibility

### 🙏 Acknowledgments

- Project Jupyter community for the amazing platform
- British Columbia film industry for inspiration
- Open source data science community
- Pandas, Matplotlib, Seaborn, and Scikit-learn maintainers
- All the learners who make this journey worthwhile

### 📊 Project Stats

- **Episodes**: 11 interactive tutorials
- **Lines of Code**: 2,300+ (including utilities)
- **Documentation**: 70KB+ comprehensive guides
- **Utility Functions**: 60+ reusable helpers
- **Quiz Questions**: Interactive validation across all episodes
- **Test Coverage**: 5 comprehensive test suites

---

## 🎬 Ready to Start Your Adventure?

**Jump into Episode 1 and join Maya as she discovers the power of data science!**

*"Let's cook up some code!" - Maya Rodriguez* 🍳👩‍💻

---

**Version**: 2.0 (Production Ready)  
**Last Updated**: December 2025  
**Status**: ✅ Complete and tested
