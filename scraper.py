import requests
from bs4 import BeautifulSoup
import json
import re
from datetime import datetime
import pytz

def parse_dividend_data(text):
    """Parse dividend announcement text into structured data - handles concatenated paragraph format"""
    data = {}
    
    # Clean up text - normalize spacing
    text = text.strip()
    
    # Extract company name (everything before "Company ID")
    if 'Company ID' in text:
        company_part = text.split('Company ID')[0].strip()
        data['company_name'] = company_part
    
    # Extract Company ID - pattern: "Company ID: - HPLDate" (extract HPL, stop before "Date")
    id_match = re.search(r'Company ID\s*:?\s*-\s*([A-Z0-9]+?)(?=Date)', text)
    if id_match:
        data['company_id'] = id_match.group(1).strip()
    
    # Extract Date of Announcement - look for dates in format 13-Jan-2026
    date_match = re.search(r'Date of (?:Announcement|Initial Announcement)\s*:?\s*-\s*(\d{1,2}-[A-Za-z]{3}-\d{4})', text, re.IGNORECASE)
    if date_match:
        data['announcement_date'] = date_match.group(1).strip()
    
    # Extract Rate of Dividend - pattern: "Rs. 1.00"
    rate_match = re.search(r'Rate of Dividend\s*:?\s*-\s*Rs\.?\s*([\d.]+)', text, re.IGNORECASE)
    if rate_match:
        data['dividend_rate'] = rate_match.group(1).strip()
    
    # Extract Dividend Type - find between "Dividend:" and "Financial Year"
    type_match = re.search(r'(?:Dividend|Interim)\s*(?:per share\s*/)?\s*([A-Za-z\s]+?)(?:Financial Year)', text, re.IGNORECASE)
    if type_match:
        type_text = type_match.group(1).strip()
        # Clean and normalize
        type_text = re.sub(r'\s+', ' ', type_text)[:100]
        
        # Categorize
        if 'First' in type_text:
            data['dividend_type'] = 'First Interim'
        elif 'Second' in type_text:
            data['dividend_type'] = 'Second Interim'
        elif 'Third' in type_text:
            data['dividend_type'] = 'Third Interim'
        elif 'Final' in type_text:
            data['dividend_type'] = 'Final'
        else:
            data['dividend_type'] = type_text[:50]
    
    # Extract Financial Year - pattern: "2025 / 2026"
    fy_match = re.search(r'Financial Year\s*:?\s*-\s*([0-9/\s]+?)(?:Shareholder|$)', text, re.IGNORECASE)
    if fy_match:
        fy_text = fy_match.group(1).strip()
        # Clean up spaces around /
        fy_text = re.sub(r'\s*/\s*', ' / ', fy_text)
        data['financial_year'] = fy_text
    
    # Extract XD Date - pattern: "23.Jan.2026" or "23-Jan-2026"
    xd_match = re.search(r'XD\s*:?\s*-\s*(\d{1,2}[.-][A-Za-z]{3}[.-]\d{4}|TBA)', text, re.IGNORECASE)
    if xd_match:
        data['xd_date'] = xd_match.group(1).strip()
    
    # Extract Record Date
    record_match = re.search(r'Record Date\s*:?\s*-\s*(\d{1,2}[.-][A-Za-z]{3}[.-]\d{4}|TBA)', text, re.IGNORECASE)
    if record_match:
        data['record_date'] = record_match.group(1).strip()
    
    # Extract Payment Date
    payment_match = re.search(r'Payment\s*:?\s*-\s*(\d{1,2}[.-][A-Za-z]{3}[.-]\d{4}|TBA)', text, re.IGNORECASE)
    if payment_match:
        data['payment_date'] = payment_match.group(1).strip()
    
    return data

def scrape_dividends():
    """Scrape dividend announcements from CSE blog"""
    url = 'https://cse-dividend-announcements.blogspot.com/'
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        dividends = []
        
        # Find all post containers
        posts = soup.find_all('div', class_='post')
        
        for post in posts:
            try:
                # Get post content
                content_div = post.find('div', class_='post-body')
                if not content_div:
                    continue
                
                # Get all text from the post body - including direct text nodes
                text_content = content_div.get_text()
                
                # Parse the dividend data
                parsed_data = parse_dividend_data(text_content)
                
                # Only add if we have all required fields
                if (parsed_data.get('company_name') and 
                    parsed_data.get('company_id') and 
                    parsed_data.get('announcement_date')):
                    dividends.append(parsed_data)
            except Exception as e:
                print(f"Error parsing post: {e}")
                continue
        
        return dividends
    
    except Exception as e:
        print(f"Error scraping blog: {e}")
        return []

def load_existing_dividends(filename='dividends.json'):
    """Load existing dividend data"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_dividends(dividends, filename='dividends.json'):
    """Save dividend data to JSON file"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(dividends, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Error saving dividends: {e}")
        return False

def merge_and_deduplicate(new_dividends, existing_dividends):
    """Merge new dividends with existing ones, removing duplicates"""
    # Create a set of existing company+announcement date combinations for deduplication
    existing_keys = {(d.get('company_id'), d.get('announcement_date')) 
                     for d in existing_dividends}
    
    merged = list(existing_dividends)
    
    for new_div in new_dividends:
        key = (new_div.get('company_id'), new_div.get('announcement_date'))
        if key not in existing_keys:
            merged.append(new_div)
            existing_keys.add(key)
    
    # Sort by announcement date (newest first)
    try:
        merged.sort(key=lambda x: datetime.strptime(x.get('announcement_date', '01-Jan-2000'), 
                                                      '%d-%b-%Y'), reverse=True)
    except:
        pass
    
    return merged

def generate_html(dividends):
    """Generate HTML table from dividend data"""
    html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CSE Dividend Announcements</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px 20px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .header p {
            font-size: 1.1em;
            opacity: 0.9;
        }
        
        .info-bar {
            background: #f0f0f0;
            padding: 15px 20px;
            display: flex;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 20px;
            border-bottom: 2px solid #ddd;
        }
        
        .info-item {
            display: flex;
            align-items: center;
            gap: 8px;
        }
        
        .info-label {
            font-weight: bold;
            color: #333;
        }
        
        .info-value {
            color: #667eea;
            font-weight: 600;
        }
        
        .controls {
            padding: 15px 20px;
            background: #f9f9f9;
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            border-bottom: 1px solid #ddd;
        }
        
        .search-box {
            flex: 1;
            min-width: 200px;
            padding: 10px 15px;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 1em;
        }
        
        .search-box:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .filter-btn {
            padding: 10px 20px;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-weight: 600;
            transition: background 0.3s;
        }
        
        .filter-btn:hover {
            background: #764ba2;
        }
        
        .filter-btn.active {
            background: #764ba2;
        }
        
        .table-wrapper {
            overflow-x: auto;
            padding: 20px;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 20px;
        }
        
        th {
            background: #667eea;
            color: white;
            padding: 15px 10px;
            text-align: left;
            font-weight: 600;
            position: sticky;
            top: 0;
        }
        
        td {
            padding: 12px 10px;
            border-bottom: 1px solid #ddd;
        }
        
        tr:hover {
            background: #f5f5f5;
        }
        
        tr:nth-child(even) {
            background: #f9f9f9;
        }
        
        .company-id {
            font-weight: 600;
            color: #667eea;
        }
        
        .dividend-rate {
            color: #27ae60;
            font-weight: 600;
        }
        
        .date {
            color: #666;
        }
        
        .footer {
            background: #f0f0f0;
            padding: 20px;
            text-align: center;
            color: #666;
            font-size: 0.9em;
            border-top: 2px solid #ddd;
        }
        
        .no-data {
            text-align: center;
            padding: 40px 20px;
            color: #666;
        }
        
        @media (max-width: 768px) {
            .header h1 {
                font-size: 1.8em;
            }
            
            .info-bar {
                flex-direction: column;
                gap: 10px;
            }
            
            .controls {
                flex-direction: column;
            }
            
            table {
                font-size: 0.9em;
            }
            
            td, th {
                padding: 8px 5px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>CSE Dividend Announcements</h1>
            <p>Colombo Stock Exchange - Dividend Information Tracker</p>
        </div>
        
        <div class="info-bar">
            <div class="info-item">
                <span class="info-label">Total Announcements:</span>
                <span class="info-value" id="total-count">0</span>
            </div>
            <div class="info-item">
                <span class="info-label">Last Updated:</span>
                <span class="info-value" id="last-updated">Loading...</span>
            </div>
            <div class="info-item">
                <span class="info-label">Companies:</span>
                <span class="info-value" id="company-count">0</span>
            </div>
        </div>
        
        <div class="controls">
            <input type="text" id="searchInput" class="search-box" placeholder="Search by company name or ID...">
            <button class="filter-btn" onclick="filterByType('all')">All</button>
            <button class="filter-btn" onclick="filterByType('upcoming')">Upcoming XD</button>
            <button class="filter-btn" onclick="filterByType('paid')">Paid</button>
        </div>
        
        <div class="table-wrapper">
            <table id="dividendTable">
                <thead>
                    <tr>
                        <th>Company</th>
                        <th>Company ID</th>
                        <th>Announcement Date</th>
                        <th>Dividend Rate (Rs.)</th>
                        <th>Type</th>
                        <th>Financial Year</th>
                        <th>XD Date</th>
                        <th>Record Date</th>
                        <th>Payment Date</th>
                    </tr>
                </thead>
                <tbody id="tableBody">
                    <tr><td colspan="9" class="no-data">Loading dividend data...</td></tr>
                </tbody>
            </table>
        </div>
        
        <div class="footer">
            <p>Data sourced from <a href="https://cse-dividend-announcements.blogspot.com/" target="_blank" style="color: #667eea; text-decoration: none;">CSE Dividend Announcements Blog</a></p>
            <p>Last refreshed: <span id="refresh-time">Fetching...</span></p>
            <p style="margin-top: 10px; font-size: 0.8em;">Auto-updated daily at 00:00 (Sri Lanka Time)</p>
        </div>
    </div>
    
    <script>
        let allDividends = [];
        
        async function loadDividends() {
            try {
                const response = await fetch('dividends.json');
                if (!response.ok) throw new Error('Failed to load data');
                
                allDividends = await response.json();
                updateStats();
                renderTable(allDividends);
                updateRefreshTime();
            } catch (error) {
                console.error('Error loading dividends:', error);
                document.getElementById('tableBody').innerHTML = 
                    '<tr><td colspan="9" class="no-data">Error loading dividend data. Please try refreshing the page.</td></tr>';
            }
        }
        
        function updateStats() {
            document.getElementById('total-count').textContent = allDividends.length;
            
            const uniqueCompanies = new Set(allDividends.map(d => d.company_id));
            document.getElementById('company-count').textContent = uniqueCompanies.size;
            
            const lastUpdated = new Date().toLocaleDateString('en-US', 
                { year: 'numeric', month: 'short', day: 'numeric' });
            document.getElementById('last-updated').textContent = lastUpdated;
        }
        
        function renderTable(data) {
            const tbody = document.getElementById('tableBody');
            
            if (!data || data.length === 0) {
                tbody.innerHTML = '<tr><td colspan="9" class="no-data">No dividend data available</td></tr>';
                return;
            }
            
            tbody.innerHTML = data.map(dividend => `
                <tr>
                    <td>${dividend.company_name || 'N/A'}</td>
                    <td class="company-id">${dividend.company_id || 'N/A'}</td>
                    <td class="date">${dividend.announcement_date || 'N/A'}</td>
                    <td class="dividend-rate">${dividend.dividend_rate || 'N/A'}</td>
                    <td>${dividend.dividend_type || 'N/A'}</td>
                    <td>${dividend.financial_year || 'N/A'}</td>
                    <td class="date">${dividend.xd_date || 'N/A'}</td>
                    <td class="date">${dividend.record_date || 'N/A'}</td>
                    <td class="date">${dividend.payment_date || 'N/A'}</td>
                </tr>
            `).join('');
        }
        
        function filterByType(type) {
            let filtered = allDividends;
            
            if (type === 'upcoming') {
                filtered = allDividends.filter(d => d.payment_date && d.payment_date !== 'TBA');
            } else if (type === 'paid') {
                // Show only paid dividends
                filtered = allDividends.filter(d => d.payment_date && d.payment_date !== 'TBA');
            }
            
            renderTable(filtered);
            
            // Update button states
            document.querySelectorAll('.filter-btn').forEach(btn => {
                btn.classList.remove('active');
            });
            event.target.classList.add('active');
        }
        
        function updateRefreshTime() {
            const sri_lanka_tz = 'Asia/Kolkata'; // Sri Lanka uses IST timezone
            const now = new Date().toLocaleString('en-US', { timeZone: sri_lanka_tz });
            document.getElementById('refresh-time').textContent = now;
        }
        
        // Search functionality
        document.getElementById('searchInput').addEventListener('input', (e) => {
            const query = e.target.value.toLowerCase();
            const filtered = allDividends.filter(d => 
                (d.company_name && d.company_name.toLowerCase().includes(query)) ||
                (d.company_id && d.company_id.toLowerCase().includes(query))
            );
            renderTable(filtered);
        });
        
        // Load data on page load
        loadDividends();
        
        // Refresh data every hour
        setInterval(loadDividends, 60 * 60 * 1000);
    </script>
</body>
</html>"""
    
    return html

if __name__ == '__main__':
    print("Scraping dividend announcements...")
    new_dividends = scrape_dividends()
    print(f"Found {len(new_dividends)} announcements")
    
    existing_dividends = load_existing_dividends()
    merged_dividends = merge_and_deduplicate(new_dividends, existing_dividends)
    
    print(f"Total announcements after merge: {len(merged_dividends)}")
    
    if save_dividends(merged_dividends):
        print("Dividends saved successfully")
        
        # Generate HTML
        html_content = generate_html(merged_dividends)
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(html_content)
        print("HTML page generated successfully")
    else:
        print("Failed to save dividends")
