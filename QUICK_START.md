# Quick Start Guide - CSE Dividend Tracker

## 5-Minute Setup

### Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `DividendTrace` (or your choice)
3. Description: `CSE Dividend Announcements Tracker`
4. Choose: **Public** (required for GitHub Pages)
5. Initialize with README (optional)
6. Click "Create repository"

### Step 2: Clone & Push Code

```bash
# Clone your new repository
git clone https://github.com/yourusername/DividendTrace.git
cd DividendTrace

# Copy the project files into this directory
# (All files from the DividendTrace folder)

# Push to GitHub
git add .
git commit -m "Initial commit: CSE Dividend Tracker"
git push origin main
```

### Step 3: Enable GitHub Pages

1. Go to your repository on GitHub
2. Click **Settings** (top right)
3. Click **Pages** (left sidebar)
4. Under "Build and deployment":
   - **Source:** Select `Deploy from a branch`
   - **Branch:** Select `main` and `/` (root)
5. Click **Save**
6. Wait 2-3 minutes for deployment

### Step 4: Check Your Site

Your page will be live at: **`https://yourusername.github.io/DividendTrace/`**

### Step 5: Enable Automatic Updates

1. Go to your repository
2. Click **Actions** tab
3. Click "I understand my workflows, go ahead and enable them"
4. Go back to **Settings** → **Actions** → **General**
5. Under "Workflow permissions":
   - Select: "Read and write permissions"
   - Check: "Allow GitHub Actions to create and approve pull requests"
6. Click **Save**

✅ **Done!** Your tracker is now live and will update daily at 00:00 SL Time

---

## Testing the Scraper

### Local Testing (Optional)

```bash
# Install Python 3.7+
# Then install dependencies:
pip install requests beautifulsoup4

# Run the scraper
python scraper.py

# This creates:
# - dividends.json (dividend data)
# - index.html (webpage)

# View locally
python -m http.server 8000
# Open: http://localhost:8000
```

### Manual Trigger in GitHub

1. Go to **Actions** tab
2. Click **"Update Dividends Daily"** workflow
3. Click **"Run workflow"** dropdown
4. Click **"Run workflow"** button
5. Check the run progress

---

## First Data Load

**Initial Run:** First time the workflow runs, it may take 2-3 minutes

**Subsequent Updates:** Only fetch new announcements (faster)

**Next Update:** Automatically at 00:00 Sri Lanka Time tomorrow

---

## Features Overview

### 📊 Interactive Table
- Search by company name or ticker
- Sort by clicking column headers
- Responsive design (mobile-friendly)

### 🔍 Filter Options
- **All** - Show all announcements
- **Upcoming XD** - Future ex-dividend dates
- **Paid** - Payment information

### 📱 Mobile Friendly
- Automatically adapts to all screen sizes
- Touch-friendly controls
- Fast loading

---

## Important Notes

⚠️ **GitHub Pages is Public**
- Your site will be visible to everyone
- This is required for automatic hosting

⚠️ **Rate Limiting**
- Blog scraper is respectful of server resources
- Updates run only once per day

⚠️ **Data Accuracy**
- Data sourced from official CSE blog
- Updated daily automatically

---

## Customization

### Change Update Time
Edit `.github/workflows/update.yml`:
```yaml
- cron: '30 18 * * *'  # Change CRON time
```

[Common CRON times]
- `0 0 * * *` = 00:00 UTC
- `30 18 * * *` = 00:00 Sri Lanka Time (UTC+5:30)
- `30 12 * * *` = 18:00 Sri Lanka Time

### Add More Fields
Edit `scraper.py` in the `parse_dividend_data()` function

### Change Styling
Edit the CSS in `scraper.py` - `generate_html()` function

---

## Troubleshooting

### Page Shows "404" or Nothing
- Wait 3-5 minutes after first setup
- Check that GitHub Pages is enabled
- Try clearing browser cache

### Workflow Not Running
- Check Actions tab for any errors
- Ensure you enabled workflows in settings
- Look for secrets/permissions issues

### No Dividend Data
- Run scraper manually to test
- Check the workflow logs in Actions tab
- Verify internet connection

### Styling Looks Broken
- Hard refresh: `Ctrl+Shift+R` (Windows) or `Cmd+Shift+R` (Mac)
- Clear browser cache
- Try a different browser

---

## File Purposes

| File | Purpose |
|------|---------|
| `scraper.py` | Fetches data & generates HTML |
| `.github/workflows/update.yml` | GitHub Actions automation config |
| `dividends.json` | Stores dividend data |
| `index.html` | Generated web page |
| `README.md` | Full documentation |
| `package.json` | Project metadata |

---

## Getting Help

1. **Check logs:** Actions → Latest run → View logs
2. **Common issues:** See README.md Troubleshooting section
3. **GitHub Support:** https://support.github.com
4. **Python issues:** Install latest Python 3.10+

---

## Next Steps

✅ Repository created and deployed  
✅ GitHub Pages enabled  
✅ Automatic updates scheduled  
✅ Data loading and displaying  

Optional:
- [ ] Customize the styling/colors
- [ ] Add your own company alerts
- [ ] Share the link with friends
- [ ] Contribute improvements

---

**Your tracker is ready! Share it: `https://yourusername.github.io/DividendTrace/`**

Questions? Check the full README.md for more details.
