#!/bin/bash
# Setup script for CSE Dividend Tracker

echo "🚀 CSE Dividend Tracker - Setup Script"
echo "======================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    echo "   Download from: https://www.python.org/downloads/"
    exit 1
fi

echo "✅ Python found: $(python3 --version)"
echo ""

# Check pip
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip is not installed"
    exit 1
fi

echo "✅ pip found"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install requests beautifulsoup4

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo ""
echo "✅ All checks passed!"
echo ""
echo "📝 Next steps:"
echo "   1. Create GitHub repository at https://github.com/new"
echo "   2. Push this code to your repository"
echo "   3. Enable GitHub Pages in repository settings"
echo "   4. Enable GitHub Actions"
echo ""
echo "🧪 To test locally:"
echo "   python3 scraper.py"
echo "   python3 -m http.server 8000"
echo "   Then open: http://localhost:8000"
echo ""
echo "For full instructions, see: QUICK_START.md"
