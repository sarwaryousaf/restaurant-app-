# 🚀 GitHub Deployment Guide

Step-by-step guide to push your Crisp Nation Restaurant Management System to GitHub.

## Prerequisites

- Git installed on your system
- GitHub account created
- Project is ready (already done! ✅)

---

## Step 1: Install Git (if not already installed)

### Check if Git is installed:
```bash
git --version
```

### If not installed, download from:
- **Windows**: https://git-scm.com/download/win
- **macOS**: `brew install git` or download from https://git-scm.com/download/mac
- **Linux**: `sudo apt-get install git` (Ubuntu/Debian)

---

## Step 2: Configure Git (First Time Only)

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

---

## Step 3: Update Project URLs

Before pushing, update the placeholder URLs in your project:

### Files to update:
1. **README.md** - Replace `YOUR_USERNAME` with your GitHub username
2. **pyproject.toml** - Replace `YOUR_USERNAME` with your GitHub username

Example: If your GitHub username is `johndoe`, change:
- `https://github.com/YOUR_USERNAME/resturant-app` 
- to `https://github.com/johndoe/resturant-app`

---

## Step 4: Initialize Git Repository

```bash
# Navigate to your project directory
cd d:\resturant-app

# Initialize Git repository (if not already initialized)
git init

# Check status
git status
```

---

## Step 5: Stage All Files

```bash
# Add all files to staging area
git add .

# Verify what will be committed
git status
```

---

## Step 6: Create Initial Commit

```bash
# Create your first commit
git commit -m "feat: initial commit with complete project structure"
```

---

## Step 7: Create GitHub Repository

1. Go to https://github.com
2. Click the **"+"** icon in the top right
3. Select **"New repository"**
4. Fill in the details:
   - **Repository name**: `resturant-app` (or your preferred name)
   - **Description**: "Modern restaurant management system with FastAPI"
   - **Visibility**: Choose Public or Private
   - **⚠️ IMPORTANT**: Do NOT initialize with README, .gitignore, or license
     (You already have these files!)
5. Click **"Create repository"**

---

## Step 8: Connect Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these:

```bash
# Add GitHub as remote origin (replace YOUR_USERNAME and REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/resturant-app.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

### Alternative: Using SSH (Recommended for frequent pushes)

If you have SSH keys set up:
```bash
git remote add origin git@github.com:YOUR_USERNAME/resturant-app.git
git branch -M main
git push -u origin main
```

---

## Step 9: Verify Upload

1. Go to your repository on GitHub
2. Refresh the page
3. You should see all your files!

---

## Step 10: Enable GitHub Features

### Enable Issues
1. Go to your repository
2. Click **Settings**
3. Scroll to **Features**
4. Check **Issues**

### Set Up Branch Protection (Optional but Recommended)
1. Go to **Settings** → **Branches**
2. Click **Add rule**
3. Branch name pattern: `main`
4. Check:
   - ✅ Require pull request reviews before merging
   - ✅ Require status checks to pass before merging

---

## 🎉 Success!

Your project is now on GitHub! Here's what you can do next:

### Share Your Project
- Share the repository URL: `https://github.com/YOUR_USERNAME/resturant-app`
- Add a description and topics in repository settings
- Add a repository banner/social preview image

### Collaborate
- Invite collaborators in Settings → Collaborators
- Create issues for features or bugs
- Accept pull requests from contributors

### Deploy
- Deploy to Vercel (see [DEPLOYMENT.md](./docs/DEPLOYMENT.md))
- Set up GitHub Pages for documentation
- Configure automated deployments

---

## 📝 Common Git Commands for Future Use

### Daily Workflow
```bash
# Check status
git status

# Stage changes
git add .

# Commit changes
git commit -m "feat: add new feature"

# Push to GitHub
git push

# Pull latest changes
git pull
```

### Branching
```bash
# Create new branch
git checkout -b feature/new-feature

# Switch branches
git checkout main

# Merge branch
git merge feature/new-feature

# Delete branch
git branch -d feature/new-feature
```

### Viewing History
```bash
# View commit history
git log

# View changes
git diff
```

---

## 🐛 Troubleshooting

### "Git is not recognized"
- Restart your terminal after installing Git
- Add Git to your PATH environment variable

### "Permission denied (publickey)"
- Set up SSH keys: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

### "Repository already exists"
- Use a different repository name
- Or delete the existing repository and try again

### "Failed to push"
- Make sure you have the correct permissions
- Check if the remote URL is correct: `git remote -v`

### Large files error
- Files over 100MB need Git LFS
- Check your database files aren't too large

---

## 📚 Additional Resources

- [GitHub Docs](https://docs.github.com)
- [Git Documentation](https://git-scm.com/doc)
- [GitHub Desktop](https://desktop.github.com/) - GUI alternative to command line
- [Conventional Commits](https://www.conventionalcommits.org/) - Commit message format

---

**Need help?** Open an issue in your repository or check the [CONTRIBUTING.md](./CONTRIBUTING.md) guide.
