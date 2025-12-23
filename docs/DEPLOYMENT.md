# Deployment Guide for Crispy Nation

You can deploy this project to **Vercel** easily. I have already created the necessary configuration files for you:
- `requirements.txt`: Lists the Python libraries needed.
- `vercel.json`: Tells Vercel how to build and run your app.

## ⚠️ Important Warning: Data Persistence

Your application currently stores orders **in memory** (inside a Python list variable). 
**Vercel is a serverless platform**, which means your application will "sleep" when not in use and "wake up" when someone visits.
**Every time it wakes up or redeploys, your orders list will be empty.**

For a real production app, you would need to connect to a database (like PostgreSQL, MongoDB, or SQLite file on a VPS). For a demo, this is fine, but be aware that data won't stick around long-term.

---

## Option 1: Deploy via GitHub (Recommended)

1.  **Push your code to GitHub**:
    - Create a new repository on GitHub.
    - Push all your files to it.

2.  **Connect to Vercel**:
    - Go to [vercel.com](https://vercel.com) and sign up/login.
    - Click **"Add New..."** -> **"Project"**.
    - Select your GitHub repository.
    - Vercel will automatically detect the `vercel.json` file.
    - Click **Deploy**.

3.  **Done!** Vercel will give you a live URL (e.g., `https://your-app.vercel.app`).

---

## Option 2: Deploy via Vercel CLI

If you have Node.js installed, you can deploy directly from your terminal:

1.  **Install Vercel CLI**:
    ```bash
    npm install -g vercel
    ```

- **Static Files**: If images or CSS don't load, ensure `api.py` is correctly mounting the static directory (it is currently set to current directory `.`).
- **Build Errors**: Check the Vercel logs. Common issues are missing dependencies in `requirements.txt`.
