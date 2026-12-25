# NexaGrowth AI — GitHub Pages Website

A responsive, multi-page static website for NexaGrowth AI. Built with HTML, CSS and vanilla JavaScript.

## Files

- `index.html` — Home
- `services.html` — Services
- `about.html` — About
- `portfolio.html` — Portfolio concepts
- `pricing.html` — Indicative packages
- `contact.html` — Contact form (mailto starter)
- `assets/css/style.css` — Shared responsive styles
- `assets/js/main.js` — Mobile navigation and contact form behavior

## Before publishing

1. Open `assets/js/main.js` and replace `hello@nexagrowthai.example` with your real business email.
2. Update the email shown in `contact.html` to match.
3. Review the indicative pricing in `pricing.html`.
4. Replace the portfolio concept cards with real work as you complete projects.
5. Add your final logo, social links, privacy policy and terms when available.

**Important:** GitHub Pages is static hosting. Do not put API keys, Supabase service-role keys, n8n credentials, or other secrets in HTML or JavaScript. In a later step, connect the public site to a secured backend endpoint with authentication/abuse controls, validation and rate limiting. Use Supabase Row Level Security for any browser-accessible database operations.

## Deploy to GitHub Pages

### Option A — Use a repository named `username.github.io`

1. Sign in to GitHub and create a **public** repository named exactly `YOUR-USERNAME.github.io`.
2. Upload all files and folders from this project to the repository root (not the ZIP file itself).
3. Commit the files to the `main` branch.
4. Open **Settings → Pages**.
5. Under **Build and deployment**, choose **Deploy from a branch**.
6. Select branch `main` and folder `/ (root)`, then Save.
7. Wait for the deployment to finish. Your website will be available at `https://YOUR-USERNAME.github.io/`.

### Option B — Use a project repository

1. Create a public repository, for example `nexagrowth-ai`.
2. Upload all project files and folders to the repository root.
3. Open **Settings → Pages**.
4. Choose **Deploy from a branch**, select `main` and `/ (root)`, then Save.
5. Your website URL will be `https://YOUR-USERNAME.github.io/nexagrowth-ai/`.

### Upload using GitHub web interface

- Open your repository.
- Select **Add file → Upload files**.
- Drag the extracted project files/folders into the upload area.
- Commit to `main`.

## Test locally

You can open `index.html` directly in a browser. For a local web server, run:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## Contact form behavior

The current contact form opens the visitor's default email app using a `mailto:` link. It does not store submissions or send them to a server. In the next infrastructure step, we can replace this with a secure n8n + Supabase workflow.
