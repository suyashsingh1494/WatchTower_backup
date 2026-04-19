# Command Center Deployment Guide

This guide explains how to migrate the Watchtower Command Center infrastructure. It is split into two halves:
1. **Automation & Backend**: Hosting the scheduled scraping/intelligence bots on your secondary laptop.
2. **Web Frontend**: Hosting the frontend pages exactly at `suyashsingh.com/job-search` and `suyashsingh.com/intelligence-hub`.

---

## 1. Laptop Setup (Automation & Bots)
To run the automated scripts (like the Web Crawler and Daily Interview question dispatcher) exactly on schedule on your second laptop, you will set up a Cron job.

### Step 1: Clone the Package
Push this local repository to GitHub, and pull it down on your secondary laptop:
```bash
# On your main machine:
git remote add origin https://github.com/yourusername/command-center-fleet.git
git branch -M main
git push -u origin main

# On your secondary laptop:
git clone https://github.com/yourusername/command-center-fleet.git
cd command-center-fleet
```

### Step 2: Configure Environment
Copy `.env.example` to `.env` on the new laptop and ensure your `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` are set.
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt # (if any dependencies are tracked external to standard libs)
```

### Step 3: Schedule with Cron
Cron is the native scheduler on macOS/Linux.
Open your cron configuration:
```bash
crontab -e
```
Add the following lines to schedule the web crawler (every 6 hours) and the daily intelligence question (every 24 hours at 9AM):
```bash
# Run Watchtower Job Scraper every 6 hours
0 */6 * * * cd "/path/to/command-center-fleet/team" && .venv/bin/python watchtower/crawler.py >> logs/cron.log 2>&1

# Run Interview Prep Sender every day at 9:00 AM
0 9 * * * cd "/path/to/command-center-fleet/team" && .venv/bin/python interview_prep/send_daily.py >> logs/cron.log 2>&1
```

---

## 2. Web Frontend (suyashsingh.com)
You requested that your primary website (`suyashsingh.com`) remain untouched, while adding two new dedicated paths:
- `suyashsingh.com/job-search`
- `suyashsingh.com/intelligence-hub`

Because this workspace contains the root `job-search/` and `intelligence-hub/` directories, you have two optimal paths depending on how `suyashsingh.com` is hosted.

**If you use GitHub Pages:**
GitHub Pages inherently routes repository names to domain subpaths.
1. Create a blank GitHub repository named exactly `job-search`.
2. Push *only* the contents of the `job-search/` folder into that repository. GitHub will automatically deploy it to `suyashsingh.github.io/job-search`, which resolves via your domain natively to `suyashsingh.com/job-search`.
3. Create a second blank repository named exactly `intelligence-hub`.
4. Push *only* the contents of the `intelligence-hub/` folder to it. 
*(This guarantees zero changes to your main site repository).*

**If you use Vercel / Netlify / Cloudflare Pages:**
Most modern hosters allow you to define a "Rewrites" rule or just drop folders inside the public directory. However, to literally "make no changes to `suyashsingh.com`", deploy the two subfolders as completely independent projects in Vercel/Netlify, and simply assign them custom subdomain HTTP rewrite records, or use the provider's native specific subpath traffic routing.
