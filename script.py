import os
from urllib.parse import urlparse
import time
from playwright.sync_api import sync_playwright

def sanitize_filename(url):
    """Convert URL to a safe filename"""
    parsed = urlparse(url)
    # Use domain + path for filename
    filename = parsed.netloc + parsed.path.replace('/', '_')
    # Remove any remaining unsafe characters
    filename = "".join(c for c in filename if c.isalnum() or c in ('-', '_'))
    return filename[:200] + '.pdf'  # Limit length

def fetch_and_save_pdf(page, url, output_dir='pdfs'):
    """Fetch a URL and save it as PDF"""
    try:
        print(f"Processing: {url}")
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Navigate to the URL
        page.goto(url, wait_until='networkidle', timeout=30000)
        
        # Generate PDF filename
        pdf_filename = sanitize_filename(url)
        pdf_path = os.path.join(output_dir, pdf_filename)
        
        # Save as PDF
        page.pdf(
            path=pdf_path,
            format='A4',
            print_background=True,
            margin={'top': '1cm', 'right': '1cm', 'bottom': '1cm', 'left': '1cm'}
        )
        
        print(f"✓ Saved: {pdf_path}")
        return True
        
    except Exception as e:
        print(f"✗ Error processing {url}: {e}")
        return False

def main(url_file='urls.txt', output_dir='pdfs', delay=1, headless=True):
    """
    Main function to process URLs from file
    
    Args:
        url_file: Path to text file containing URLs (one per line)
        output_dir: Directory to save PDFs
        delay: Delay between requests in seconds
        headless: Run browser in headless mode (invisible)
    """
    try:
        # Read URLs from file
        with open(url_file, 'r') as f:
            urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        
        print(f"Found {len(urls)} URLs to process\n")
        
        # Start Playwright
        with sync_playwright() as p:
            # Launch browser
            browser = p.chromium.launch(headless=headless)
            page = browser.new_page()
            
            # Process each URL
            success_count = 0
            for i, url in enumerate(urls, 1):
                print(f"[{i}/{len(urls)}] ", end='')
                if fetch_and_save_pdf(page, url, output_dir):
                    success_count += 1
                
                # Delay between requests to be polite
                if i < len(urls):
                    time.sleep(delay)
            
            # Close browser
            browser.close()
        
        print(f"\n{'='*50}")
        print(f"Complete! Successfully processed {success_count}/{len(urls)} URLs")
        print(f"PDFs saved in: {output_dir}/")
        
    except FileNotFoundError:
        print(f"Error: Could not find '{url_file}'")
        print("Please create a text file with one URL per line.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Run the script with default settings
    # Customize these parameters as needed:
    main(
        url_file='urls.txt',      # Input file with URLs
        output_dir='pdfs',        # Output directory for PDFs
        delay=1,                  # Delay between requests (seconds)
        headless=True             # Set to False to see browser window
    )