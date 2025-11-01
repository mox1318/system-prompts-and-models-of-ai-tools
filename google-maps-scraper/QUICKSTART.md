# Quick Start Guide

## Installation

### 1. Install Dependencies

```bash
# Option A: Use the setup script
./setup.sh

# Option B: Manual installation
pip3 install -r requirements.txt
playwright install chromium
```

## Google Sheets Setup (5 minutes)

### Step 1: Create Google Cloud Project
1. Go to https://console.cloud.google.com/
2. Click "Select a project" → "New Project"
3. Name it "Google Maps Scraper" → Create

### Step 2: Enable Google Sheets API
1. In the search bar, type "Google Sheets API"
2. Click on it and press "Enable"

### Step 3: Create Service Account
1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "Service Account"
3. Name: "maps-scraper" → Create and Continue → Done

### Step 4: Download Credentials
1. Click on the service account you just created
2. Go to "Keys" tab
3. "Add Key" → "Create New Key" → JSON
4. Save the downloaded file as `credentials.json` in this folder

### Step 5: Get Service Account Email
Open `credentials.json` and copy the `client_email` value.
It looks like: `maps-scraper@your-project.iam.gserviceaccount.com`

## Usage

### Option 1: Create New Spreadsheet (Easiest)

```bash
python3 main.py "Tour Operators in Assam"
```

The script will:
- Create a new spreadsheet automatically
- Print the spreadsheet URL
- You can then share it with yourself

### Option 2: Use Existing Spreadsheet

1. Open your Google Spreadsheet
2. Click "Share"
3. Paste the service account email
4. Give "Editor" permission
5. Copy the spreadsheet ID from URL:
   `https://docs.google.com/spreadsheets/d/SPREADSHEET_ID/edit`

```bash
python3 main.py "Tour Operators in Assam" --spreadsheet-id "YOUR_SPREADSHEET_ID"
```

## Examples

```bash
# Basic usage - creates new spreadsheet
python3 main.py "Restaurants in Mumbai"

# Get more results
python3 main.py "Hotels in Goa" --max-results 50

# Use existing spreadsheet
python3 main.py "Cafes in Delhi" --spreadsheet-id "your-id-here"

# Create new with custom name
python3 main.py "Gyms in Bangalore" --create-new --spreadsheet-name "Fitness Centers"

# Debug mode (show browser)
python3 main.py "Bookstores in Kolkata" --show-browser --max-results 5
```

## Troubleshooting

### "No module named 'dotenv'"
Run: `pip3 install -r requirements.txt`

### "Credentials file not found"
Make sure `credentials.json` is in the project folder

### "Failed to authenticate"
- Check that `credentials.json` is valid JSON
- Verify Google Sheets API is enabled

### "Failed to open spreadsheet"
- Share the spreadsheet with the service account email
- Or use `--create-new` to create a new one

### "No results found"
- Check your internet connection
- Try a different search query
- Use `--show-browser` to see what's happening

## Tips

1. **Start small**: Test with `--max-results 5` first
2. **Debug mode**: Use `--show-browser` to see the scraping process
3. **New spreadsheet**: Easiest option for first-time users
4. **Share after**: Use `--share-with your@email.com` to share automatically

## Need Help?

Check the full README.md for detailed documentation.
