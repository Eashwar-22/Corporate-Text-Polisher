# Deployment Guide: Hugging Face Spaces

This project is configured for deployment on **Hugging Face Spaces** using the **Docker SDK**.

## Prerequisites
1.  A Hugging Face account ([Sign up](https://huggingface.co/join)).
2.  `git` and `git-lfs` installed locally.

## Steps

### 1. Create a New Space
1.  Go to [huggingface.co/new-space](https://huggingface.co/new-space).
2.  **Space name**: `passive-aggressive-polisher` (or similar).
3.  **License**: MIT (optional).
4.  **SDK**: Select **Docker**.
5.  **Space Hardware**: **CPU Basic (Free)** is sufficient for this `t5-small` model.

### 2. Setup Git LFS (Local)
Ensure Git Large File Storage is initialized to handle the model weights.

```bash
git lfs install
```

### 3. Push to Hugging Face
You can deploy by pushing this repository directly to the Space's remote.

```bash
# Initialize git if not already done
git init

# Add the Hugging Face remote (replace YOUR_USERNAME)
git remote add space https://huggingface.co/spaces/YOUR_USERNAME/passive-aggressive-polisher

# Add all files
git add .

# Commit
git commit -m "Initial deployment"

# Push to the Space
git push -f space main
```

### 4. Monitor Build
Go to your Space's URL (e.g., `https://huggingface.co/spaces/YOUR_USERNAME/passive-aggressive-polisher`).
Click on the **"App"** tab (or "Build" logs) to watch the Docker build process. It may take a few minutes.

## Troubleshooting
- **Build Errors**: Check the "Logs" tab.
- **Model Loading**: If the app starts but the specific model isn't found, ensure `git lfs` actually uploaded the `.pth` file (it should be ~120MB, not a pointer file).
