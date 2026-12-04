# My Workspace

A small website that lists the folders and files you push to this repository, plus your public GitHub projects. It is hosted free on GitHub Pages, so you can open it from any device with the link.

## One-time setup

1. Create a GitHub repository (for example `workspace`). It must be public for free GitHub Pages.
2. Open `index.html` and edit the CONFIG block at the top: your name, title, and `githubUser`.
3. Push this folder to the repository (or use "Add file, Upload files" on github.com and drag everything in, including the `.github` folder).
4. In the repository go to Settings, Pages, and set Source to "GitHub Actions".
5. Go to the Actions tab and wait for "Build and deploy site" to finish. Your link is `https://YOUR-USERNAME.github.io/workspace/`.

## Adding things later

Put folders inside `files/`, then push:

    git add .
    git commit -m "Add files"
    git push

The action rebuilds the file list automatically. Each file can be up to 100 MB, and the whole site should stay under 1 GB.

## Keep sensitive documents private

A GitHub Pages site is public to anyone who has the link. Do not put IDs, contracts, payslips or anything confidential in `files/`.

Instead:
1. Create a second repository called `vault` and set it to Private.
2. Push your important documents there. You can open them from anywhere by signing in to GitHub (the GitHub mobile app works well).
3. Set `vaultUrl` in the CONFIG block of `index.html` so the site shows an "Open private vault" button.

Also turn on two-factor authentication for your GitHub account.
