#!/usr/bin/env python
"""
HTML to PDF Converter using Playwright
Converts HTML files with MathJax equations to PDF format
"""

import asyncio
from pathlib import Path
from playwright.async_api import async_playwright
import sys


async def convert_html_to_pdf(html_path: str, pdf_path: str = None):
    """
    Convert an HTML file to PDF, waiting for MathJax to render

    Args:
        html_path: Path to the input HTML file
        pdf_path: Path to the output PDF file (optional, defaults to same name with .pdf extension)
    """
    html_file = Path(html_path).resolve()

    if not html_file.exists():
        print(f"Error: HTML file not found: {html_file}")
        sys.exit(1)

    # Determine output PDF path
    if pdf_path is None:
        pdf_file = html_file.with_suffix('.pdf')
    else:
        pdf_file = Path(pdf_path).resolve()

    print(f"Converting: {html_file.name}")
    print(f"Output: {pdf_file.name}")

    async with async_playwright() as p:
        # Launch browser
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Load HTML file
        file_url = html_file.as_uri()
        print(f"Loading HTML from: {file_url}")
        await page.goto(file_url, wait_until='networkidle')

        # Wait for MathJax to finish rendering
        print("Waiting for MathJax to render...")
        try:
            # Wait for MathJax initialization
            await page.wait_for_function(
                "typeof MathJax !== 'undefined' && MathJax.typesetPromise !== undefined",
                timeout=10000
            )

            # Wait for MathJax to complete typesetting
            await page.evaluate("MathJax.typesetPromise()")

            # Additional wait to ensure all equations are rendered
            await page.wait_for_timeout(2000)

            print("MathJax rendering completed")
        except Exception as e:
            print(f"Warning: MathJax rendering check failed: {e}")
            print("Proceeding with PDF generation anyway...")

        # Generate PDF with proper margins and format
        print("Generating PDF...")
        await page.pdf(
            path=str(pdf_file),
            format='A4',
            margin={
                'top': '20mm',
                'right': '20mm',
                'bottom': '20mm',
                'left': '20mm'
            },
            print_background=True,
            display_header_footer=False
        )

        await browser.close()

    print(f"\n[OK] PDF created successfully: {pdf_file}")
    print(f"  File size: {pdf_file.stat().st_size / 1024:.1f} KB")

    return pdf_file


if __name__ == "__main__":
    # Default to report.html in current directory
    if len(sys.argv) > 1:
        html_input = sys.argv[1]
    else:
        html_input = "report.html"

    # Optional: specify output PDF path
    pdf_output = sys.argv[2] if len(sys.argv) > 2 else None

    # Run the conversion
    asyncio.run(convert_html_to_pdf(html_input, pdf_output))
