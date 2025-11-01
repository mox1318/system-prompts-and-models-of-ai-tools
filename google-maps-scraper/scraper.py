"""
Google Maps Scraper
Extracts business information from Google Maps search results
"""

from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout
import time
import re


class GoogleMapsScraper:
    def __init__(self, headless=True):
        self.headless = headless
        self.results = []
    
    def scrape(self, query, max_results=20):
        """
        Scrape Google Maps for the given query
        
        Args:
            query (str): Search query (e.g., "Tour Operators in Assam")
            max_results (int): Maximum number of results to scrape
            
        Returns:
            list: List of dictionaries containing business information
        """
        print(f"Starting scrape for: {query}")
        self.results = []
        
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=self.headless)
            page = browser.new_page()
            
            try:
                # Navigate to Google Maps
                page.goto("https://www.google.com/maps", timeout=60000)
                page.wait_for_timeout(2000)
                
                # Search for the query
                search_box = page.locator('input[id="searchboxinput"]')
                search_box.fill(query)
                search_box.press("Enter")
                
                # Wait for results to load
                page.wait_for_timeout(3000)
                
                # Wait for the results panel
                try:
                    page.wait_for_selector('div[role="feed"]', timeout=10000)
                except PlaywrightTimeout:
                    print("No results found or timeout waiting for results")
                    browser.close()
                    return []
                
                # Scroll to load more results
                self._scroll_results(page, max_results)
                
                # Extract business information
                self._extract_businesses(page, max_results)
                
            except Exception as e:
                print(f"Error during scraping: {str(e)}")
            finally:
                browser.close()
        
        print(f"Scraped {len(self.results)} businesses")
        return self.results
    
    def _scroll_results(self, page, max_results):
        """Scroll through the results panel to load more businesses"""
        scrollable_div = page.locator('div[role="feed"]')
        
        for _ in range(10):  # Scroll multiple times
            try:
                # Get current number of results
                current_results = page.locator('div[role="feed"] > div').count()
                
                if current_results >= max_results:
                    break
                
                # Scroll down
                scrollable_div.evaluate("el => el.scrollTop = el.scrollHeight")
                page.wait_for_timeout(2000)
                
            except Exception as e:
                print(f"Scroll error: {str(e)}")
                break
    
    def _extract_businesses(self, page, max_results):
        """Extract business information from the results"""
        # Get all business cards in the feed
        business_cards = page.locator('div[role="feed"] > div > div > a').all()
        
        count = 0
        for card in business_cards:
            if count >= max_results:
                break
            
            try:
                # Click on the business card to open details
                card.click()
                page.wait_for_timeout(2000)
                
                # Extract information
                business_data = self._extract_business_details(page)
                
                if business_data:
                    self.results.append(business_data)
                    count += 1
                    print(f"Extracted: {business_data['name']}")
                
            except Exception as e:
                print(f"Error extracting business: {str(e)}")
                continue
    
    def _extract_business_details(self, page):
        """Extract detailed information from a business page"""
        try:
            business_data = {
                'name': '',
                'rating': '',
                'address': '',
                'phone': '',
                'website': ''
            }
            
            # Extract business name
            try:
                name_elem = page.locator('h1').first
                business_data['name'] = name_elem.inner_text(timeout=2000)
            except:
                business_data['name'] = 'N/A'
            
            # Extract rating
            try:
                rating_elem = page.locator('div[role="img"][aria-label*="stars"]').first
                rating_text = rating_elem.get_attribute('aria-label')
                rating_match = re.search(r'([\d.]+)\s*stars?', rating_text)
                if rating_match:
                    business_data['rating'] = rating_match.group(1)
                else:
                    business_data['rating'] = 'N/A'
            except:
                business_data['rating'] = 'N/A'
            
            # Extract address
            try:
                address_button = page.locator('button[data-item-id="address"]').first
                business_data['address'] = address_button.get_attribute('aria-label').replace('Address: ', '')
            except:
                business_data['address'] = 'N/A'
            
            # Extract phone number
            try:
                phone_button = page.locator('button[data-item-id*="phone"]').first
                phone_text = phone_button.get_attribute('aria-label')
                phone_match = re.search(r'Phone:\s*(.+)', phone_text)
                if phone_match:
                    business_data['phone'] = phone_match.group(1)
                else:
                    business_data['phone'] = 'N/A'
            except:
                business_data['phone'] = 'N/A'
            
            # Extract website
            try:
                website_button = page.locator('a[data-item-id="authority"]').first
                business_data['website'] = website_button.get_attribute('href')
            except:
                business_data['website'] = 'N/A'
            
            return business_data
            
        except Exception as e:
            print(f"Error extracting details: {str(e)}")
            return None


if __name__ == "__main__":
    # Test the scraper
    scraper = GoogleMapsScraper(headless=False)
    results = scraper.scrape("Tour Operators in Assam", max_results=5)
    
    for result in results:
        print("\n" + "="*50)
        print(f"Name: {result['name']}")
        print(f"Rating: {result['rating']}")
        print(f"Address: {result['address']}")
        print(f"Phone: {result['phone']}")
        print(f"Website: {result['website']}")
