# Website Status Checker

This small local web app checks Études en France or any public HTTP/HTTPS website and sends a desktop notification when it becomes active.

## Run it

1. Open PowerShell in this folder.
2. Run `python server.py`.
3. Open <http://localhost:8000>.
4. Click **Check now** and allow notifications when the browser asks.

Keep the browser page and the PowerShell window open for automatic checks. The app checks every 30 seconds and notifies when a site changes from unavailable to active.

## GitHub Pages

The repository includes a Pages deployment workflow. In the GitHub repository, open **Settings → Pages**, select **GitHub Actions** as the source, and run the **Deploy to GitHub Pages** workflow if it has not started automatically.

GitHub Pages is static, so its browser-only mode checks HTTPS reachability and cannot read exact cross-origin HTTP status codes. Run `python server.py` locally for more accurate HTTP status checks.
