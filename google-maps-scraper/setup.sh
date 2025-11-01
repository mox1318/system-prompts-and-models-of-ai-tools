#!/bin/bash
# Setup script for Google Maps Scraper

echo "=========================================="
echo "Google Maps Scraper - Setup"
echo "=========================================="

# Check Python version
echo ""
echo "Checking Python version..."
python3 --version

# Install Python dependencies
echo ""
echo "Installing Python dependencies..."
pip3 install -r requirements.txt

# Install Playwright browsers
echo ""
echo "Installing Playwright browsers..."
playwright install chromium

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Set up Google Cloud Project and enable Sheets API"
echo "2. Create service account and download credentials.json"
echo "3. Place credentials.json in this directory"
echo "4. Run: python3 main.py \"Your Search Query\""
echo ""
echo "See README.md for detailed instructions"
