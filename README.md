# HTML to PDF Skill for Claude Code

Convert HTML files to PDF format with support for JavaScript rendering (MathJax, charts, interactive elements).

## Installation

### For Personal Use

Copy this skill to your personal skills directory:

```bash
cp -r html2pdf-skill ~/.claude/skills/html2pdf
```

### For Team/Project Use

Copy this skill to your project's skills directory:

```bash
cp -r html2pdf-skill .claude/skills/html2pdf
```

## Requirements

The script requires Playwright and Chromium browser:

```bash
pip install playwright
playwright install chromium
```

## Quick Start

```bash
python scripts/html_to_pdf.py <input.html> [output.pdf]
```

## Features

- **JavaScript Rendering**: Waits for MathJax and other JavaScript libraries to complete rendering
- **High Quality Output**: A4 format with proper margins (20mm all sides)
- **Background Preservation**: Includes CSS backgrounds and colors
- **Auto-detection**: Automatically detects MathJax and waits for typesetting to complete
- **Flexible Naming**: Output filename optional (defaults to input name with .pdf extension)

## Usage Examples

```bash
# Convert report.html to report.pdf (same name)
python scripts/html_to_pdf.py report.html

# Specify custom output name
python scripts/html_to_pdf.py document.html final_report.pdf

# Convert from any directory (use absolute paths)
python scripts/html_to_pdf.py /path/to/file.html /path/to/output.pdf
```

## Common Use Cases

- Scientific reports with LaTeX equations (MathJax)
- Research papers and academic documents
- Data visualization dashboards with charts
- Documentation sites with code syntax highlighting
- Any HTML content requiring JavaScript rendering

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
