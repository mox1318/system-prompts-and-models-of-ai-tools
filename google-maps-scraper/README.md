# Google Maps Scraper with Google Sheets Integration

A Python tool that scrapes business information from Google Maps and automatically appends the data to Google Sheets.

## Features

- 🔍 Scrapes Google Maps search results
- 📊 Extracts: Business Name, Rating, Address, Phone Number, Website
- 📝 Automatically appends data to Google Sheets
- 🎯 Simple command-line interface
- ⚙️ Configurable number of results
- 🔄 Supports both existing and new spreadsheets

## Prerequisites

- Python 3.8 or higher
- Google Cloud Project with Sheets API enabled
- Service Account credentials

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Install Playwright Browsers

```bash
playwright install chromium
```

### 3. Set Up Google Sheets API

#### Step 1: Create a Google Cloud Project
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one

#### Step 2: Enable Google Sheets API
1. Navigate to "APIs & Services" > "Library"
2. Search for "Google Sheets API"
3. Click "Enable"

#### Step 3: Create Service Account
1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "Service Account"
3. Fill in the service account details
4. Click "Create and Continue"
5. Skip optional steps and click "Done"

#### Step 4: Create and Download Credentials
1. Click on the created service account
2. Go to "Keys" tab
3. Click "Add Key" > "Create New Key"
4. Choose "JSON" format
5. Download the file and rename it to `credentials.json`
6. Place `credentials.json` in the project root directory

#### Step 5: Share Your Spreadsheet (if using existing spreadsheet)
1. Open your Google Spreadsheet
2. Click "Share"
3. Add the service account email (found in credentials.json as `client_email`)
4. Give it "Editor" permissions

### 4. Configure Environment (Optional)

Copy `.env.example` to `.env` and set your default spreadsheet:

```bash
cp .env.example .env
```

Edit `.env`:
```
SPREADSHEET_ID=your-spreadsheet-id-here
# OR
SPREADSHEET_NAME=My Google Maps Data
```

## Usage

### Basic Usage

Scrape and create a new spreadsheet:

```bash
python main.py "Tour Operators in Assam"
```

### Advanced Usage

#### Specify maximum results:
```bash
python main.py "Restaurants in Mumbai" --max-results 30
```

#### Use existing spreadsheet by ID:
```bash
python main.py "Hotels in Goa" --spreadsheet-id "your-spreadsheet-id"
```

#### Use existing spreadsheet by name:
```bash
python main.py "Cafes in Delhi" --spreadsheet-name "My Data"
```

#### Create new spreadsheet with custom name:
```bash
python main.py "Gyms in Bangalore" --create-new --spreadsheet-name "Fitness Centers"
```

#### Show browser window (for debugging):
```bash
python main.py "Bookstores in Kolkata" --show-browser
```

#### Share spreadsheet with email:
```bash
python main.py "Bakeries in Chennai" --share-with "user@example.com"
```

### Command Line Options

```
positional arguments:
  query                 Search query for Google Maps

optional arguments:
  -h, --help            Show help message
  --max-results N       Maximum number of results to scrape (default: 20)
  --headless            Run browser in headless mode (default: True)
  --show-browser        Show browser window during scraping
  --credentials PATH    Path to credentials JSON (default: credentials.json)
  --spreadsheet-id ID   Google Sheets spreadsheet ID
  --spreadsheet-name NAME  Google Sheets spreadsheet name
  --create-new          Create a new spreadsheet
  --share-with EMAIL    Email address to share spreadsheet with
```

## Output Format

The scraper creates/updates a Google Sheet with the following columns:

| Timestamp | Business Name | Rating | Address | Phone Number | Website |
|-----------|---------------|--------|---------|--------------|---------|
| 2024-11-01 10:30:00 | Example Business | 4.5 | 123 Main St | +1234567890 | https://example.com |

## Examples

### Example 1: Quick Start
```bash
python main.py "Coffee Shops in Seattle"
```
This will:
- Scrape up to 20 coffee shops in Seattle
- Create a new spreadsheet named "Google Maps - Coffee Shops in Seattle"
- Append all data to the spreadsheet

### Example 2: Large Dataset
```bash
python main.py "Dentists in New York" --max-results 50
```
Scrapes up to 50 results.

### Example 3: Append to Existing Sheet
```bash
python main.py "Plumbers in Boston" --spreadsheet-name "Service Providers"
```
Appends data to an existing spreadsheet named "Service Providers".

### Example 4: Debug Mode
```bash
python main.py "Pet Stores in Austin" --show-browser --max-results 5
```
Shows the browser window and scrapes only 5 results for testing.

## Troubleshooting

### "Credentials file not found"
- Ensure `credentials.json` is in the project root directory
- Check the file name is exactly `credentials.json`

### "Failed to authenticate with Google Sheets"
- Verify your credentials.json is valid
- Ensure Google Sheets API is enabled in your Google Cloud project

### "Failed to open spreadsheet"
- Check that the service account email has access to the spreadsheet
- Verify the spreadsheet ID or name is correct

### "No results found"
- Try a different search query
- Check your internet connection
- Use `--show-browser` to see what's happening

### Browser Issues
- Run `playwright install chromium` to ensure browsers are installed
- Try using `--show-browser` to debug

## Notes

- The scraper respects Google Maps' structure as of November 2024
- Scraping speed depends on your internet connection
- Google Maps may rate-limit requests if you scrape too aggressively
- Always comply with Google's Terms of Service

## License

MIT License - feel free to use and modify as needed.

## Support

For issues or questions, please check:
1. This README for common solutions
2. Ensure all dependencies are installed
3. Verify Google Cloud setup is correct
4. Check that credentials.json is valid

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.
