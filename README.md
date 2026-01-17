# CSE Dividend Announcements Tracker

Automated web-based tracker for Colombo Stock Exchange dividend announcements. Fetches latest dividend data daily at 00:00 Sri Lanka time and displays it in an interactive HTML table.

## Features

✅ **Automated Daily Updates** - Scrapes blog at 00:00 Sri Lanka Time  
✅ **Interactive Table** - Search and filter dividend announcements  
✅ **Comprehensive Data** - Company name, ID, announcement date, dividend rate, financial year, XD date, record date, payment date  
✅ **100% Free** - Uses GitHub Actions, GitHub Pages, and free services  
✅ **Mobile Responsive** - Works on all devices  
✅ **Real-time Updates** - Automatically commits changes to repository  

## Data Fields

| Field | Description |
|-------|-------------|
| Company | Full company name |
| Company ID | Stock ticker symbol |
| Announcement Date | Date of dividend announcement |
| Dividend Rate | Dividend per share in Rs. |
| Type | Interim/Final dividend type |
| Financial Year | Fiscal year for dividend |
| XD Date | Ex-dividend date |
| Record Date | Record date for dividend |
| Payment Date | Dividend payment date |

## Setup Instructions

### 1. Fork or Clone Repository

```bash
git clone https://github.com/yourusername/DividendTrace.git
cd DividendTrace
```

### 2. Enable GitHub Pages

1. Go to repository Settings → Pages
2. Under "Build and deployment":
   - Source: `Deploy from a branch`
   - Branch: `main` (or your main branch)
   - Folder: `/ (root)`
3. Click Save

### 3. Enable GitHub Actions

1. Go to Actions tab
2. Click "I understand my workflows, go ahead and enable them"

### 4. First Run (Local Testing - Optional)

```bash
# Install dependencies
pip install requests beautifulsoup4

# Run scraper
python scraper.py

# Serve locally
python -m http.server 8000
# Then visit http://localhost:8000
```

### 5. View Your Page

- Your page will be available at: `https://yourusername.github.io/DividendTrace/`
- The scraper runs automatically at 00:00 Sri Lanka Time daily
- Manually trigger updates from Actions tab if needed

## File Structure

```
DividendTrace/
├── .github/
│   └── workflows/
│       └── update.yml          # GitHub Actions workflow
├── scraper.py                   # Main scraper script
├── index.html                   # Generated HTML page
├── dividends.json              # Dividend data (JSON)
├── package.json                # Project metadata
├── README.md                   # This file
└── .gitignore                  # Git ignore patterns
```

## Automation Details

**Update Schedule:** Daily at 00:00 Sri Lanka Time (IST UTC+5:30)  
**Trigger:** GitHub Actions workflow (`update.yml`)  
**Frequency:** Automatic via CRON job  
**Manual Trigger:** Available in GitHub Actions UI  

## Search & Filter

- **Search Box**: Find by company name or ticker symbol
- **Filter Buttons**: 
  - All - Show all announcements
  - Upcoming XD - Filter by upcoming dates
  - Paid - Show paid dividends

## Data Source

Data is sourced from: https://cse-dividend-announcements.blogspot.com/

The scraper extracts:
- Company information
- Dividend rates and types
- Important dates (XD, Record, Payment)
- Financial year information

## Troubleshooting

### GitHub Actions Not Running
1. Check Actions tab for workflow status
2. Enable Actions in repository settings
3. Verify `.github/workflows/update.yml` exists and is valid

### No Data Appearing
1. Check that `dividends.json` was created
2. Run `python scraper.py` manually
3. Check browser console for JavaScript errors

### Styling Issues
1. Clear browser cache (Ctrl+Shift+Del)
2. Hard refresh page (Ctrl+Shift+R)
3. Check that `index.html` was generated

## Customization

### Change Update Time

Edit `.github/workflows/update.yml`:
```yaml
- cron: '30 18 * * *'  # Change this CRON expression
```

### Modify Table Columns

Edit `scraper.py` - `generate_html()` function to add/remove table columns

### Change Styling

Edit the `<style>` section in `generate_html()` function

## Performance Notes

- Initial scrape may take 2-3 minutes
- Subsequent updates are incremental (only new data)
- Deduplication prevents duplicate entries
- Data is sorted by announcement date (newest first)

## Requirements

- Python 3.7+
- requests library
- beautifulsoup4 library
- GitHub account (free tier works)

## License

MIT License - Feel free to use and modify

## Support

For issues or improvements:
1. Check existing issues
2. Create a new issue with details
3. Include error messages and screenshots

## Future Enhancements

- [ ] Email notifications for new dividends
- [ ] CSV export functionality
- [ ] Company-specific alerts
- [ ] Dividend history graphs
- [ ] Mobile app integration

---

**Made with ❤️ for Sri Lankan investors**

Last Updated: January 17, 2026
