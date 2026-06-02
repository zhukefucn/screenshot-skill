# HTML Screenshot Skill

A flexible OpenClaw skill for converting HTML files or URLs to PNG screenshots using Playwright.

## Features

- **Flexible Input/Output**: Supports CLI arguments, environment variables, or JSON config files
- **Full-Page Capture**: Capture entire page or just the visible viewport
- **Custom Viewport**: Adjust browser window size (default: 1920x1080)
- **Multiple Wait Strategies**: `load`, `domcontentloaded`, `networkidle`, `commit`
- **Timeout Control**: Configurable timeout for slow-loading pages
- **URL Support**: Works with local files and remote URLs (http://, https://, file://)
- **Auto-Output Path**: Automatically generates output filename if not specified

## Quick Start

### Installation

```bash
# Install dependencies
pip install playwright
playwright install chromium
```

### Basic Usage

```bash
# Minimal usage (auto-generates output path)
python scripts/screenshot_html.py input.html

# Explicit output path
python scripts/screenshot_html.py input.html output.png

# URL screenshot
python scripts/screenshot_html.py https://example.com example.png

# Custom viewport
python scripts/screenshot_html.py input.html output.png --viewport 1920 1080

# Visible area only (not full page)
python scripts/screenshot_html.py input.html output.png --no-full-page
```

## Configuration Methods

### 1. CLI Arguments (Simple Tasks)

```bash
python scripts/screenshot_html.py <html_path> [output_path] [options]
```

**Options:**
- `--html-path, -i`: HTML file or URL to capture
- `--output-path, -o`: Output PNG file path
- `--viewport WIDTH HEIGHT`: Viewport size (default: 1920 1080)
- `--full-page/--no-full-page`: Capture full page or visible area
- `--wait-until`: Wait condition (`load`, `domcontentloaded`, `networkidle`, `commit`)
- `--timeout`: Timeout in milliseconds (default: 30000)
- `--config`: Path to JSON config file

### 2. Config File (Complex/Reusable Tasks)

Create a `config.json` file:

```json
{
  "html_path": "input.html",
  "output_path": "output.png",
  "viewport_width": 1920,
  "viewport_height": 1080,
  "full_page": true,
  "wait_until": "networkidle",
  "timeout": 30000
}
```

Run with config:

```bash
python scripts/screenshot_html.py --config config.json
```

### 3. Environment Variables (Pipeline Integration)

```bash
export SCREENSHOT_HTML_PATH=input.html
export SCREENSHOT_OUTPUT_PATH=output.png
export SCREENSHOT_VIEWPORT_WIDTH=1920
export SCREENSHOT_VIEWPORT_HEIGHT=1080
export SCREENSHOT_FULL_PAGE=true
export SCREENSHOT_WAIT_UNTIL=networkidle
export SCREENSHOT_TIMEOUT=30000

python scripts/screenshot_html.py
```

## Configuration Priority

Highest to lowest:
1. CLI arguments
2. Environment variables
3. Config file (`config.json` or specified via `--config`)
4. Default values

## Examples

### Example 1: Simple Local HTML

```bash
python scripts/screenshot_html.py index.html
# Output: index.png (auto-generated)
```

### Example 2: URL with Custom Output

```bash
python scripts/screenshot_html.py https://example.com example.png --no-full-page
```

### Example 3: Mobile Viewport

```bash
python scripts/screenshot_html.py input.html mobile.png --viewport 375 667
```

### Example 4: Using Config File

```bash
# config.json
{
  "html_path": "dashboard.html",
  "output_path": "dashboard_full.png",
  "full_page": true,
  "viewport_width": 1920,
  "viewport_height": 1080
}

# Run
python scripts/screenshot_html.py --config config.json
```

### Example 5: Environment Variables for CI/CD

```bash
# In your CI pipeline
export SCREENSHOT_HTML_PATH=$CI_INPUT_FILE
export SCREENSHOT_OUTPUT_PATH=$CI_OUTPUT_FILE
export SCREENSHOT_FULL_PAGE=true

python scripts/screenshot_html.py
```

## Python API

The script can also be imported as a module:

```python
from scripts.screenshot_html import take_screenshot

success = take_screenshot(
    html_path="input.html",
    output_path="output.png",
    viewport_width=1920,
    viewport_height=1080,
    full_page=True,
    wait_until="networkidle",
    timeout=30000,
    config_file=None  # or "config.json"
)
```

## Troubleshooting

### Error: playwright is not installed

```bash
pip install playwright
```

### Error: Executable doesn't exist

```bash
playwright install chromium
```

### Timeout Error

- Increase `--timeout` value (default: 30000ms)
- Check if HTML file has slow-loading resources
- Try `--wait-until load` instead of `networkidle`

### Chinese Characters in Path

- Use raw strings in Python: `r"C:\path\文件.html"`
- Or forward slashes: `"C:/path/文件.html"`
- The script automatically converts to `file://` URI

### Auto-Generated Output Path

- For local files: `input.html` → `input.png`
- For URLs: `https://example.com` → `example_com.png`

## Requirements

- Python 3.7+
- playwright (`pip install playwright`)
- Chromium browser (`playwright install chromium`)

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

OpenClaw Skill Creator

## Changelog

### v1.0.0 (2026-06-02)
- Initial release
- Support for CLI arguments, environment variables, and config files
- Full-page and viewport capture options
- Multiple wait strategies
- Timeout control
- URL and local file support
- Auto-output path generation
