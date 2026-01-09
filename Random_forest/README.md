# ML Classification with Random Forest

This is a simple Streamlit app that uses a Random Forest Classifier to classify the Iris dataset.

## What it contains
- `classification.py` — Streamlit app that trains a Random Forest on the Iris dataset, displays model performance, and provides UI sliders to predict new samples (with probabilities).
- `requirements.txt` — Python dependencies used by the project.

## Quick start (recommended)
1. Create and activate a Python virtual environment:

   Windows (PowerShell):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:

   ```powershell
   streamlit run classification.py
   ```

4. Open the link Streamlit prints (usually http://localhost:8501) to access the UI.

## Git & GitHub
To initialize a local Git repository and push to GitHub (replace placeholders):

```powershell
cd "D:\DL practice\Streamlit\ML_Classification"
# initialize repo
git init
# create and populate .gitignore (already included)
# stage & commit
git add .
git commit -m "Initial commit: Add Streamlit ML classification app"
# set main branch and add remote
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
# push to GitHub
git push -u origin main
```

> Use Git Credential Manager or a Personal Access Token (PAT) when prompted for HTTPS authentication, or set up SSH.

## Suggested next steps
- Add a `README.md` (done). Add badges or a short demo GIF if you like.
- Add more sidebar controls to tune the model (max_depth, min_samples_split, etc.).
- Add tests or CI (GitHub Actions) for automated checks.

## Notes
- The repository already contains a `requirements.txt`. If you update dependencies, update that file and commit the change.
- The `.gitignore` file includes common Python, notebook, Streamlit and virtualenv patterns, and ignores the local `311/` venv.

---

If you want, I can now: 
- run the `git` commands for you once `git` is installed locally, or
- create the GitHub repository and push (I would need your repo name and permission to use a token/gh CLI).
