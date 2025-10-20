# URL-TO-PDF

A simple Python script that converts web pages to PDF files using Playwright. Perfect for saving articles, documentation, or any web content for offline reading.

## Features

- Batch conversion of multiple URLs to PDF
- Automatic filename generation from URLs
- Network idle detection for complete page loading
- Customizable PDF output (A4 format with margins)
- Progress tracking with detailed logging
- Error handling for failed conversions
- Rate limiting to be respectful to servers

## Requirements

- Python 3.7+
- Playwright

## Installation

1. Clone or download this repository

2. Create a virtual environment (recommended):
```bash
python -m venv URL-TO-PDF
source URL-TO-PDF/bin/activate  # On Windows: URL-TO-PDF\Scripts\activate
```

3. Install dependencies:
```bash
pip install playwright
```

4. Install Playwright browsers:
```bash
playwright install chromium
```

## Usage

### Basic Usage

1. Create a text file named [urls.txt](urls.txt) with one URL per line:
```
https://www.example.com/article1
https://www.example.com/article2
https://www.example.com/article3
```

2. Run the script:
```bash
python script.py
```

3. PDFs will be saved in the `pdfs/` directory

### Advanced Usage

Customize the script behavior by modifying the parameters in [script.py:95-100](script.py#L95-L100):

```python
main(
    url_file='urls.txt',      # Input file with URLs
    output_dir='pdfs',        # Output directory for PDFs
    delay=1,                  # Delay between requests (seconds)
    headless=True             # Set to False to see browser window
)
```

#### Parameters:

- `url_file` (str): Path to the text file containing URLs (default: 'urls.txt')
- `output_dir` (str): Directory where PDFs will be saved (default: 'pdfs')
- `delay` (int/float): Delay in seconds between processing URLs (default: 1)
- `headless` (bool): Run browser in headless mode (default: True)

### URL File Format

The [urls.txt](urls.txt) file supports:
- One URL per line
- Empty lines (ignored)
- Comments starting with `#` (ignored)

Example:
```
# Technical articles
https://www.linkedin.com/blog/engineering/infrastructure/...
https://blog.vllm.ai/2025/09/05/anatomy-of-vllm.html

# Documentation
https://www.baseten.co/blog/ai-inference-explained/
```

## How It Works

1. The script reads URLs from the input file
2. Launches a Chromium browser using Playwright
3. For each URL:
   - Navigates to the page
   - Waits for network idle (ensures page is fully loaded)
   - Generates a safe filename from the URL
   - Saves the page as a PDF with A4 format and 1cm margins
   - Adds a delay before processing the next URL
4. Reports success/failure for each conversion

## Output

PDFs are saved with automatically generated filenames based on the URL:
- Domain and path are used for the filename
- Special characters are removed for filesystem compatibility
- Filenames are limited to 200 characters
- Extension is always `.pdf`

Example: `https://example.com/blog/article` → `examplecom_blog_article.pdf`

## Error Handling

The script includes comprehensive error handling:
- Invalid URLs are skipped with error messages
- Timeout failures (30 seconds per page)
- Network errors
- File system errors
- Individual URL failures don't stop the batch process

## Customization

### PDF Options

Modify the PDF settings in [script.py:31-36](script.py#L31-L36):

```python
page.pdf(
    path=pdf_path,
    format='A4',                  # Paper format
    print_background=True,        # Include background graphics
    margin={                      # Page margins
        'top': '1cm',
        'right': '1cm',
        'bottom': '1cm',
        'left': '1cm'
    }
)
```

Available options:
- `format`: 'Letter', 'Legal', 'A4', etc.
- `landscape`: True/False
- `print_background`: True/False
- `scale`: 0.1 to 2 (default: 1)

### Browser Options

Modify browser launch settings in [script.py:65](script.py#L65):

```python
browser = p.chromium.launch(
    headless=headless,
    # Additional options:
    # slow_mo=100,           # Slow down by 100ms
    # args=['--start-maximized']
)
```

## Troubleshooting

### Browser not installed
If you get an error about browsers not being installed:
```bash
playwright install chromium
```

### Timeout errors
Increase the timeout in [script.py:24](script.py#L24):
```python
page.goto(url, wait_until='networkidle', timeout=60000)  # 60 seconds
```

### Rate limiting
If you're getting blocked by websites, increase the delay:
```python
delay=2  # or higher
```

## License

This project is open source and available for personal and commercial use.

## Contributing

Feel free to submit issues or pull requests for improvements!

## Acknowledgments

Built with [Playwright](https://playwright.dev/) - a powerful browser automation library.
