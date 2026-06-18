# 🛠️ FashionAI Studio - From Scratch Installation Guide

This guide will help you set up and run FashionAI Studio on a fresh system.

## 📋 Prerequisites

Before starting, ensure you have the following installed:

1.  **Python 3.10 or higher**
    *   Download from [python.org](https://www.python.org/downloads/)
    *   **Important:** Check "Add Python to PATH" during installation.
2.  **Node.js (LTS version recommended)**
    *   Download from [nodejs.org](https://nodejs.org/)
    *   Includes `npm` (Node Package Manager).

---

## 🚀 One-Click Setup & Launch (Recommended)

The easiest way to get started is by using the **`run.bat`** file in the root directory.

1.  **Double-click `run.bat`**.
2.  The script will automatically:
    *   Check for Python and Node.js.
    *   Create a virtual environment and install Python dependencies.
    *   Install frontend dependencies (`npm install`).
    *   Create a `.env` file from the example if it doesn't exist.
    *   **Start the entire system** (API Server + React Frontend).

---

## 🔧 Step-by-Step Installation (Manual)

If you prefer to set up the components manually, follow these steps:

### Step 1: Get the Code
Clone the repository or download and extract the ZIP file to your preferred directory (e.g., `C:\Archive\Coding\dsi`).

### Step 2: Python Backend Setup
1.  Open a terminal in the project root.
2.  Create and activate a virtual environment:
    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    pip install flask flask-cors customtkinter
    ```

### Step 3: Configure Environment Variables
1.  Copy `.env.example` to `.env`.
2.  Open `.env` and add your API tokens for HuggingFace, Replicate, and Gemini.

### Step 4: React Frontend Setup
1.  Navigate to the frontend directory:
    ```bash
    cd "Fashion Design App Homepage"
    ```
2.  Install dependencies:
    ```bash
    npm install
    ```

---

## 🏃 Running the Application (Manual)

1.  **Terminal 1 (Backend):**
    ```bash
    venv\Scripts\activate
    python api_server.py
    ```
2.  **Terminal 2 (Frontend):**
    ```bash
    cd "Fashion Design App Homepage"
    npm run dev
    ```

---

## ✅ Verification & Troubleshooting

### Run Diagnostics
Double-click **`RUN_DIAGNOSTICS.bat`** to verify your installation. This script checks:
*   Python version and environment.
*   Required files and packages.
*   Successfully launching the Desktop Studio components.

### Accessing the App
1.  Open your browser to [http://localhost:3000](http://localhost:3000).
2.  Navigate to the **Dashboard**.
3.  Click the **+ (Create)** icon and then the **Launch FashionAI Studio** button.
4.  The Python desktop window should open automatically!

---

## 📁 Key File Locations
*   `api_server.py`: The backend bridge.
*   `src/main.py`: The main desktop application logic.
*   `Fashion Design App Homepage/`: The source code for the web interface.
