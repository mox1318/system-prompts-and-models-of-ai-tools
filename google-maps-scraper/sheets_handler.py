"""
Google Sheets Handler
Manages authentication and data appending to Google Sheets
"""

import gspread
from google.oauth2.service_account import Credentials
import os
from datetime import datetime


class GoogleSheetsHandler:
    def __init__(self, credentials_file='credentials.json'):
        """
        Initialize Google Sheets handler
        
        Args:
            credentials_file (str): Path to Google service account credentials JSON
        """
        self.credentials_file = credentials_file
        self.client = None
        self.spreadsheet = None
        self.worksheet = None
        
    def authenticate(self):
        """Authenticate with Google Sheets API"""
        try:
            if not os.path.exists(self.credentials_file):
                raise FileNotFoundError(
                    f"Credentials file not found: {self.credentials_file}\n"
                    "Please download your service account credentials from Google Cloud Console"
                )
            
            # Define the scope
            scopes = [
                'https://www.googleapis.com/auth/spreadsheets',
                'https://www.googleapis.com/auth/drive'
            ]
            
            # Authenticate
            creds = Credentials.from_service_account_file(
                self.credentials_file,
                scopes=scopes
            )
            self.client = gspread.authorize(creds)
            print("Successfully authenticated with Google Sheets API")
            return True
            
        except Exception as e:
            print(f"Authentication error: {str(e)}")
            return False
    
    def open_spreadsheet(self, spreadsheet_name=None, spreadsheet_id=None):
        """
        Open a spreadsheet by name or ID
        
        Args:
            spreadsheet_name (str): Name of the spreadsheet
            spreadsheet_id (str): ID of the spreadsheet (from URL)
        """
        try:
            if not self.client:
                raise Exception("Not authenticated. Call authenticate() first.")
            
            if spreadsheet_id:
                self.spreadsheet = self.client.open_by_key(spreadsheet_id)
            elif spreadsheet_name:
                self.spreadsheet = self.client.open(spreadsheet_name)
            else:
                raise ValueError("Either spreadsheet_name or spreadsheet_id must be provided")
            
            # Get or create the first worksheet
            try:
                self.worksheet = self.spreadsheet.sheet1
            except:
                self.worksheet = self.spreadsheet.add_worksheet(title="Sheet1", rows=1000, cols=10)
            
            print(f"Opened spreadsheet: {self.spreadsheet.title}")
            return True
            
        except Exception as e:
            print(f"Error opening spreadsheet: {str(e)}")
            return False
    
    def create_spreadsheet(self, title):
        """
        Create a new spreadsheet
        
        Args:
            title (str): Title for the new spreadsheet
        """
        try:
            if not self.client:
                raise Exception("Not authenticated. Call authenticate() first.")
            
            self.spreadsheet = self.client.create(title)
            self.worksheet = self.spreadsheet.sheet1
            
            print(f"Created new spreadsheet: {title}")
            print(f"Spreadsheet URL: https://docs.google.com/spreadsheets/d/{self.spreadsheet.id}")
            
            # Initialize with headers
            self._setup_headers()
            
            return True
            
        except Exception as e:
            print(f"Error creating spreadsheet: {str(e)}")
            return False
    
    def _setup_headers(self):
        """Set up column headers in the worksheet"""
        headers = ['Timestamp', 'Business Name', 'Rating', 'Address', 'Phone Number', 'Website']
        
        try:
            # Check if headers already exist
            existing_values = self.worksheet.row_values(1)
            if not existing_values or existing_values[0] != 'Timestamp':
                self.worksheet.update('A1:F1', [headers])
                print("Headers added to spreadsheet")
        except Exception as e:
            print(f"Error setting up headers: {str(e)}")
    
    def append_data(self, data_list):
        """
        Append scraped data to the spreadsheet
        
        Args:
            data_list (list): List of dictionaries containing business data
        """
        try:
            if not self.worksheet:
                raise Exception("No worksheet selected. Call open_spreadsheet() or create_spreadsheet() first.")
            
            # Ensure headers exist
            self._setup_headers()
            
            # Prepare rows to append
            rows = []
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            for data in data_list:
                row = [
                    timestamp,
                    data.get('name', 'N/A'),
                    data.get('rating', 'N/A'),
                    data.get('address', 'N/A'),
                    data.get('phone', 'N/A'),
                    data.get('website', 'N/A')
                ]
                rows.append(row)
            
            # Append all rows at once
            if rows:
                self.worksheet.append_rows(rows)
                print(f"Successfully appended {len(rows)} rows to spreadsheet")
                return True
            else:
                print("No data to append")
                return False
                
        except Exception as e:
            print(f"Error appending data: {str(e)}")
            return False
    
    def get_spreadsheet_url(self):
        """Get the URL of the current spreadsheet"""
        if self.spreadsheet:
            return f"https://docs.google.com/spreadsheets/d/{self.spreadsheet.id}"
        return None
    
    def share_spreadsheet(self, email, role='writer'):
        """
        Share the spreadsheet with an email address
        
        Args:
            email (str): Email address to share with
            role (str): Permission role ('reader', 'writer', 'owner')
        """
        try:
            if not self.spreadsheet:
                raise Exception("No spreadsheet selected")
            
            self.spreadsheet.share(email, perm_type='user', role=role)
            print(f"Spreadsheet shared with {email} as {role}")
            return True
            
        except Exception as e:
            print(f"Error sharing spreadsheet: {str(e)}")
            return False


if __name__ == "__main__":
    # Test the sheets handler
    handler = GoogleSheetsHandler()
    
    if handler.authenticate():
        # Create a test spreadsheet
        handler.create_spreadsheet("Google Maps Scraper Test")
        
        # Test data
        test_data = [
            {
                'name': 'Test Business 1',
                'rating': '4.5',
                'address': '123 Test St, Test City',
                'phone': '+1234567890',
                'website': 'https://example.com'
            },
            {
                'name': 'Test Business 2',
                'rating': '4.0',
                'address': '456 Demo Ave, Demo Town',
                'phone': '+0987654321',
                'website': 'https://example2.com'
            }
        ]
        
        handler.append_data(test_data)
        print(f"\nSpreadsheet URL: {handler.get_spreadsheet_url()}")
