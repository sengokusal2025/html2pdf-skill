---
name: html2pdf
description: Convert HTML files to PDF format with support for JavaScript rendering (MathJax, charts, interactive elements). Use when users need to convert HTML documents to PDF, especially those containing mathematical equations, scientific notation, or dynamic content that requires JavaScript execution.
---

# HTML to PDF Converter

Convert HTML files to high-quality PDF documents with proper rendering of JavaScript-based content like MathJax equations, charts, and interactive elements.

## Quick Start

Use the bundled script for most conversions:

```bash
python scripts/html_to_pdf.py <input.html> [output.pdf]
```

**Examples:**

```bash
# Convert report.html to report.pdf (same name)
python scripts/html_to_pdf.py report.html

# Specify custom output name
python scripts/html_to_pdf.py document.html final_report.pdf

# Convert from any directory (use absolute paths)
python scripts/html_to_pdf.py /path/to/file.html /path/to/output.pdf
```

## Features

- **JavaScript Rendering**: Waits for MathJax and other JavaScript libraries to complete rendering
- **High Quality Output**: A4 format with proper margins (20mm all sides)
- **Background Preservation**: Includes CSS backgrounds and colors
- **Auto-detection**: Automatically detects MathJax and waits for typesetting to complete
- **Flexible Naming**: Output filename optional (defaults to input name with .pdf extension)

## How It Works

The script uses Playwright with Chromium to:

1. Load the HTML file in a headless browser
2. Wait for network to be idle (external resources loaded)
3. Detect and wait for MathJax typesetting if present
4. Generate PDF with print-optimized settings
5. Save to specified location

## Requirements

The script requires Playwright and Chromium browser:

```bash
pip install playwright
playwright install chromium
```

These dependencies are automatically handled when the user first runs the script.

## Troubleshooting

**MathJax not rendering:**
- The script waits up to 10 seconds for MathJax to initialize
- Additional 2-second buffer ensures all equations render
- If issues persist, check browser console warnings

**File not found errors:**
- Ensure HTML file exists at specified path
- Use absolute paths for files outside current directory
- Windows paths with spaces should work correctly (URI encoding applied)

**Unicode output errors (Windows):**
- Script uses `[OK]` marker instead of special characters
- Compatible with Windows cp932/Shift-JIS console encoding

## Advanced Usage

For programmatic use, import and call the async function:

```python
import asyncio
from html_to_pdf import convert_html_to_pdf

asyncio.run(convert_html_to_pdf("input.html", "output.pdf"))
```

## Common Use Cases

- Scientific reports with LaTeX equations (MathJax)
- Research papers and academic documents
- Data visualization dashboards with charts
- Documentation sites with code syntax highlighting
- Any HTML content requiring JavaScript rendering
