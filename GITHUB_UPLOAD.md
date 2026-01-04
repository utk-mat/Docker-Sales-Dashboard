# GitHub Upload Instructions

## Current Status
✅ Git repository initialized
✅ All files committed locally
⚠️ Need to push to GitHub (authentication required)

## Option 1: Using GitHub CLI (Recommended)

If you have GitHub CLI installed:

```bash
gh auth login
git push -u origin main
```

## Option 2: Using Personal Access Token

1. **Create a Personal Access Token:**
   - Go to: https://github.com/settings/tokens
   - Click "Generate new token (classic)"
   - Select scopes: `repo` (full control of private repositories)
   - Copy the token

2. **Push using token:**
   ```bash
   git push -u origin main
   ```
   - When prompted for username: enter your GitHub username
   - When prompted for password: paste the token (not your password)

## Option 3: Using SSH (If SSH keys are set up)

```bash
git remote set-url origin git@github.com:utk-mat/Docker-Sales-Dashboard.git
git push -u origin main
```

## Option 4: Manual Upload via GitHub Web Interface

If push continues to fail:

1. Go to: https://github.com/utk-mat/Docker-Sales-Dashboard
2. Click "uploading an existing file"
3. Drag and drop all files from the project directory
4. Commit directly to main branch

## Troubleshooting Large File (65MB CSV)

If you encounter issues with the large CSV file:

### Option A: Use Git LFS
```bash
# Install Git LFS first
brew install git-lfs  # macOS
# or download from: https://git-lfs.github.com/

git lfs install
git lfs track "*.csv"
git add .gitattributes
git add "Amazon Sale Report(in).csv"
git commit -m "Add CSV file with Git LFS"
git push -u origin main
```

### Option B: Exclude CSV from Git
```bash
# Add CSV to .gitignore
echo "Amazon Sale Report(in).csv" >> .gitignore

# Remove from git (keep local file)
git rm --cached "Amazon Sale Report(in).csv"
git commit -m "Remove large CSV file from git"
git push -u origin main

# Add note in README about downloading CSV separately
```

## Verify Upload

After successful push, verify at:
https://github.com/utk-mat/Docker-Sales-Dashboard

You should see all project files including:
- Dockerfile
- docker-compose.yml
- app.py
- templates/
- README.md
- All other project files

