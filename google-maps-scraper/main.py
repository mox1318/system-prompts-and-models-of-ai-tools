#!/usr/bin/env python3
"""
Google Maps Scraper - Main CLI
Scrapes Google Maps and appends data to Google Sheets
"""

import argparse
import os
import sys
from dotenv import load_dotenv
from scraper import GoogleMapsScraper
from sheets_handler import GoogleSheetsHandler


def main():
    # Load environment variables
    load_dotenv()
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description='Scrape Google Maps and append data to Google Sheets',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py "Tour Operators in Assam"
  python main.py "Restaurants in Mumbai" --max-results 30
  python main.py "Hotels in Goa" --spreadsheet-id "your-spreadsheet-id"
  python main.py "Cafes in Delhi" --create-new --spreadsheet-name "My Scraper Results"
        """
    )
    
    parser.add_argument(
        'query',
        type=str,
        help='Search query for Google Maps (e.g., "Tour Operators in Assam")'
    )
    
    parser.add_argument(
        '--max-results',
        type=int,
        default=20,
        help='Maximum number of results to scrape (default: 20)'
    )
    
    parser.add_argument(
        '--headless',
        action='store_true',
        default=True,
        help='Run browser in headless mode (default: True)'
    )
    
    parser.add_argument(
        '--show-browser',
        action='store_true',
        help='Show browser window during scraping'
    )
    
    parser.add_argument(
        '--credentials',
        type=str,
        default='credentials.json',
        help='Path to Google service account credentials JSON (default: credentials.json)'
    )
    
    parser.add_argument(
        '--spreadsheet-id',
        type=str,
        help='Google Sheets spreadsheet ID (from URL)'
    )
    
    parser.add_argument(
        '--spreadsheet-name',
        type=str,
        help='Google Sheets spreadsheet name'
    )
    
    parser.add_argument(
        '--create-new',
        action='store_true',
        help='Create a new spreadsheet'
    )
    
    parser.add_argument(
        '--share-with',
        type=str,
        help='Email address to share the spreadsheet with'
    )
    
    args = parser.parse_args()
    
    # Determine headless mode
    headless = args.headless and not args.show_browser
    
    print("="*60)
    print("Google Maps Scraper")
    print("="*60)
    print(f"Query: {args.query}")
    print(f"Max Results: {args.max_results}")
    print(f"Browser Mode: {'Headless' if headless else 'Visible'}")
    print("="*60)
    
    # Step 1: Scrape Google Maps
    print("\n[1/3] Scraping Google Maps...")
    scraper = GoogleMapsScraper(headless=headless)
    results = scraper.scrape(args.query, max_results=args.max_results)
    
    if not results:
        print("\n❌ No results found. Exiting.")
        return 1
    
    print(f"\n✓ Successfully scraped {len(results)} businesses")
    
    # Step 2: Authenticate with Google Sheets
    print("\n[2/3] Connecting to Google Sheets...")
    sheets_handler = GoogleSheetsHandler(credentials_file=args.credentials)
    
    if not sheets_handler.authenticate():
        print("\n❌ Failed to authenticate with Google Sheets")
        print("Please ensure your credentials.json file is valid")
        return 1
    
    # Step 3: Open or create spreadsheet
    print("\n[3/3] Preparing spreadsheet...")
    
    if args.create_new:
        spreadsheet_name = args.spreadsheet_name or f"Google Maps - {args.query}"
        if not sheets_handler.create_spreadsheet(spreadsheet_name):
            print("\n❌ Failed to create spreadsheet")
            return 1
    else:
        # Try to open existing spreadsheet
        spreadsheet_id = args.spreadsheet_id or os.getenv('SPREADSHEET_ID')
        spreadsheet_name = args.spreadsheet_name or os.getenv('SPREADSHEET_NAME')
        
        if not spreadsheet_id and not spreadsheet_name:
            print("\n⚠️  No spreadsheet specified. Creating a new one...")
            spreadsheet_name = f"Google Maps - {args.query}"
            if not sheets_handler.create_spreadsheet(spreadsheet_name):
                print("\n❌ Failed to create spreadsheet")
                return 1
        else:
            if not sheets_handler.open_spreadsheet(
                spreadsheet_name=spreadsheet_name,
                spreadsheet_id=spreadsheet_id
            ):
                print("\n❌ Failed to open spreadsheet")
                return 1
    
    # Step 4: Append data to spreadsheet
    print("\nAppending data to spreadsheet...")
    if not sheets_handler.append_data(results):
        print("\n❌ Failed to append data")
        return 1
    
    # Share spreadsheet if requested
    if args.share_with:
        print(f"\nSharing spreadsheet with {args.share_with}...")
        sheets_handler.share_spreadsheet(args.share_with)
    
    # Display results
    print("\n" + "="*60)
    print("✓ SUCCESS!")
    print("="*60)
    print(f"Scraped: {len(results)} businesses")
    print(f"Spreadsheet: {sheets_handler.get_spreadsheet_url()}")
    print("="*60)
    
    # Display sample results
    print("\nSample Results:")
    for i, result in enumerate(results[:3], 1):
        print(f"\n{i}. {result['name']}")
        print(f"   Rating: {result['rating']}")
        print(f"   Address: {result['address']}")
        print(f"   Phone: {result['phone']}")
        print(f"   Website: {result['website']}")
    
    if len(results) > 3:
        print(f"\n... and {len(results) - 3} more")
    
    print("\n✓ All data has been appended to Google Sheets!")
    print(f"View your spreadsheet: {sheets_handler.get_spreadsheet_url()}")
    
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)
