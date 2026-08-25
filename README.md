### Streamlit Desktop App Shell (Streamlit + pywebview)

This repository contains a clean boilerplate template for running a local **Streamlit** web application inside a native desktop GUI window using **pywebview**. It features a modern, clean top-navigation layout rather than the default Streamlit sidebar. 

To bypass conflicts where both Streamlit and pywebview demand control of Python's primary thread, this project uses a detached subprocess architecture. Streamlit serves the interface quietly in the background while pywebview handles the native desktop application loop. 

### 🚀 Quick Start

### 1. Prerequisites

Ensure you have Python 3.8 or higher installed on your system. 

### 2. Installation

Clone the repository and install the required dependencies using your favorite virtual environment wrapper: 

bash

# Clone the repository
git clone 
cd YOUR_REPO_NAME

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate

# Install dependencies
pip install requirements.txt

### 3. Running the Application

Launch the main wrapper script from your terminal: 

bash

python main.py

### 📂 Project Architecture

* **main.py**: The desktop entry point. It renders the primary pywebview application frame.
* **app_ui.py**: The frontend code layout. It holds your core Streamlit interface code, style injection tricks, and the top navbar navigation blocks.