# GitHub Publishing Guide

This project is designed for a public GitHub repository with both in-repository documentation and a separate GitHub Wiki.

## 1. Create the public repository

1. Sign in to GitHub and create a new repository named `crowdstrike-threat-hunt-hub`.
2. Set visibility to **Public**.
3. Do not initialize it with a README, license, or `.gitignore` because this starter project already contains them.
4. Copy the repository's HTTPS or SSH URL.

## 2. Push this project

From the project directory:

```bash
git init
git add .
git commit -m "Initial CrowdStrike Threat Hunt Hub structure"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/crowdstrike-threat-hunt-hub.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If you use SSH, use the SSH URL GitHub provides.

## 3. Publish the GitHub Wiki

GitHub Wiki is a separate Git repository and must be enabled for the project.

1. Open the repository on GitHub.
2. Go to **Settings** and confirm that **Wikis** is enabled (availability can depend on repository/account settings).
3. Open the **Wiki** tab and create the first page if GitHub requires initialization.
4. Clone the wiki repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/crowdstrike-threat-hunt-hub.wiki.git
   ```

5. Copy the Markdown files from this project's `Wiki/` directory into the cloned wiki directory. The `Home.md` file becomes the wiki home page.
6. Commit and push:

   ```bash
   cd crowdstrike-threat-hunt-hub.wiki
   git add .
   git commit -m "Publish initial threat hunting wiki"
   git push
   ```

You can repeat the copy/commit/push process whenever the `Wiki/` source pages change. Keep the repository's `Wiki/` directory as the canonical source.

## 4. Optional GitHub Pages

This starter includes an optional `mkdocs.yml` and GitHub Actions workflow. The primary experience remains GitHub README + folders + Wiki, as requested. If you later want a polished documentation website, install MkDocs Material and enable GitHub Pages using GitHub Actions.

For an optional local preview:

```bash
python -m pip install -r requirements-docs.txt
mkdocs serve
```

To publish the optional site, push to `main` and enable **Settings → Pages → Build and deployment → GitHub Actions**. The workflow in `.github/workflows/docs.yml` deploys the MkDocs site.

## 5. Authentication

Use GitHub's normal browser sign-in, Git Credential Manager, or SSH keys. Do not hardcode a personal access token in scripts, Markdown, workflow files, or repository history.
