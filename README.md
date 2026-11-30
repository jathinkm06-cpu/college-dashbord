# College Management & Analytics Dashboard

A Python and Streamlit mini-project with five modules:
1. Login
2. Sales Analysis
3. Student Profile
4. Student Feedback
5. Image Upload

## Requirements
- Python 3.9 or newer
- Visual Studio Code
- Internet connection for installing Python packages

## Run locally

1. Open this folder in Visual Studio Code.
2. Open the VS Code terminal (`Terminal` → `New Terminal`).
3. Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, use Command Prompt:
   ```cmd
   .venv\Scripts\activate.bat
   ```

4. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

5. Start the app:
   ```bash
   python -m streamlit run app.py
   ```

6. Open the local URL shown in the terminal, usually http://localhost:8501.

## Demo login
- Username: `admin`
- Password: `admin123`

## Sales CSV format
The CSV must contain these columns:
`Product, Category, Region, Units, Unit_Price`

A sample `sales.csv` is included.

## Push to GitHub

Create an empty repository on GitHub (do not add a README or .gitignore there if you already have them in this project). Then run these commands in the VS Code terminal, replacing the URL with your own repository URL:

```bash
git init
git add .
git commit -m "Initial college dashboard project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

## Important project notes
- Login credentials are hard-coded only for a classroom demonstration. This is not production-grade authentication.
- Student profiles, feedback, and uploaded images are held in Streamlit session state / the current browser session. They are not permanently stored in a database.
- Add a database and secure password hashing if you extend this project for real-world use.
