# GEMINI.md

## Project Overview

This project, "Code & Cuisine," is a gamified Jupyter Notebook tutorial series designed to teach data science concepts to beginners. The series follows the story of Maya Rodriguez, a food truck owner who uses data science to build her business.

The tutorials are written in Python and leverage a variety of popular data science libraries, including:

*   **Jupyter:** For creating interactive notebooks.
*   **Pandas:** For data manipulation and analysis.
*   **Matplotlib & Seaborn:** For data visualization.
*   **Scikit-learn:** For machine learning.
*   **Voila:** For rendering Jupyter notebooks as interactive web applications.

The project is structured as a series of 10 "episodes," each in its own Jupyter Notebook. The episodes guide the user through a narrative, with challenges and achievements to unlock along the way.

## Building and Running

There are two primary ways to engage with this tutorial series:

### 1. Recommended Method (Interactive Web App)

This method is ideal for learners who want to follow the story and complete the interactive exercises without seeing the underlying code.

1.  Navigate to the `Jupyter-note` directory in your terminal.
2.  Run the launcher script:
    ```bash
    .\launch_tutorial.bat
    ```
3.  When prompted, enter the episode number you wish to start (e.g., `1`).
4.  Your web browser will open the selected episode as an interactive web application, powered by Voila.

### 2. Developer Method (Jupyter Notebook)

This method is for developers or learners who want to see, edit, and experiment with the code inside the Jupyter Notebooks.

1.  **Prerequisites:**
    *   Ensure you have Python and a virtual environment manager (like `venv`) installed.
    *   It is recommended to use the provided virtual environment in the `.venv` directory.

2.  **Installation:**
    *   Activate the virtual environment:
        ```bash
        .\.venv\Scripts\activate
        ```
    *   Install the required Python packages:
        ```bash
        pip install -r code-cuisine-tutorial\requirements.txt
        ```

3.  **Running the Notebooks:**
    *   Start Jupyter Lab or Jupyter Notebook:
        ```bash
        jupyter lab
        ```
    *   Navigate to the `code-cuisine-tutorial/episodes` directory.
    *   Open the desired notebook file (e.g., `01_mayas_digital_kitchen_setup.ipynb`).

## Development Conventions

*   **Gamified Learning:** The tutorials employ a gamified approach with a narrative, characters, and achievements to make learning more engaging.
*   **Episodic Structure:** The content is divided into 10 distinct episodes, each building upon the last.
*   **Directory Organization:**
    *   `code-cuisine-tutorial/episodes/`: Contains the Jupyter Notebooks for each episode.
    *   `code-cuisine-tutorial/datasets/`: Holds the data files used in the tutorials.
    *   `code-cuisine-tutorial/src/`: Intended for Python source code and modules.
*   **Dependencies:** All Python dependencies are listed in `code-cuisine-tutorial/requirements.txt`.
*   **Virtual Environment:** A Python virtual environment is provided in the `.venv` directory to ensure a consistent development environment.
*   **Interactive Mode:** The `voila` library is used to present the notebooks in a clean, interactive format for the end-user.
