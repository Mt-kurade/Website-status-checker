# Website Status Checker

This small local web app checks Études en France or any public HTTP/HTTPS website and sends a desktop notification when it becomes active.

## Run it

1. Open PowerShell in this folder.
2. Run `python server.py`.
3. Open <http://localhost:8000>.
4. Click **Check now** and allow notifications when the browser asks.

Keep the browser page and the PowerShell window open for automatic checks. The app checks every 30 seconds and notifies when a site changes from unavailable to active.
