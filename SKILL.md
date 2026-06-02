---
name: html-screenshot
description: Convert HTML files or URLs to PNG screenshots using Playwright. Use when user asks to screenshot HTML files, capture web pages as images, convert local HTML to PNG, or take full-page screenshots. Supports flexible input/output via CLI arguments, environment variables, or config files. Works with local HTML files and URLs (http://, https://, file://).
---

# HTML Screenshot Skill

Capture full-page or viewport screenshots of HTML files or web pages using Playwright and Chromium.

## Quick Start

### Basic Usage (CLI arguments)

```bash
python scripts/screenshot_html.py <html_path> [output_path] [options]
```

**Examples:**
```bash
# Minimal - auto-generates output path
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

### Advanced Usage (Config File)

```bash
# Use JSON config file
python scripts/screenshot_html.py --config config.json
```

Example `config.json`:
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

### Environment Variables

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

## Prerequisites

Required Python packages:
```bash
pip install playwright
playwright install chromium
```

## Core Capabilities

1. **Flexible input methods** - CLI args, environment variables, or config file
2. **Auto-generated output path** - If not specified, derives from input filename
3. **Full-page or viewport capture** - `full_page=True/False`
4. **Customizable viewport** - Adjust browser window size
5. **Wait strategies** - `wait_until`: "load", "domcontentloaded", "networkidle", "commit"
6. **Timeout control** - configurable timeout in milliseconds
7. **Local and URL support** - file://, http://, https://

## Configuration Priority

Highest to lowest:
1. CLI arguments
2. Environment variables
3. Config file (`config.json` or specified via `--config`)
4. Default values

## Workflow

### Step 1: Install Dependencies

```bash
pip install playwright
playwright install chromium
```

### Step 2: Choose Configuration Method

**Option A: CLI arguments (simple tasks)**
```bash
python scripts/screenshot_html.py input.html output.png --viewport 1920 1080
```

**Option B: Config file (complex/reusable tasks)**
```bash
# Create config.json
echo '{"html_path": "input.html", "output_path": "output.png"}' > config.json

# Run with config
python scripts/screenshot_html.py --config config.json
```

**Option C: Environment variables (pipeline integration)**
```bash
export SCREENSHOT_HTML_PATH=input.html
export SCREENSHOT_OUTPUT_PATH=output.png
python scripts/screenshot_html.py
```

### Step 3: Verify Output

Check that the PNG file was created at the specified output path (or auto-generated path).

## Script API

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

## Command-Line Arguments

```
positional arguments:
  html_path_pos         HTML file or URL to capture
  output_path_pos       Output PNG file path

optional arguments:
  -h, --help           Show help message
  --html-path, -i      HTML file or URL to capture
  --output-path, -o    Output PNG file path
  --viewport WIDTH HEIGHT
                        Viewport size (default: 1920 1080)
  --full-page           Capture full page (default: True)
  --no-full-page        Capture only visible area
  --wait-until {load,domcontentloaded,networkidle,commit}
                        Wait condition (default: networkidle)
  --timeout MS          Timeout in milliseconds (default: 30000)
  --config PATH         Path to JSON config file
```

## Troubleshooting

**Error: playwright is not installed**
```bash
pip install playwright
```

**Error: Executable doesn't exist**
```bash
playwright install chromium
```

**Timeout error**
- Increase `--timeout` value (default: 30000ms)
- Check if HTML file has slow-loading resources
- Try `--wait-until load` instead of `networkidle`

**Chinese characters in path**
- Use raw strings in Python: `r"C:\path\文件.html"`
- Or forward slashes: `"C:/path/文件.html"`
- The script automatically converts to `file://` URI

**Auto-generated output path**
- For local files: `input.html` → `input.png`
- For URLs: `https://example.com` → `example_com.png`

## Resources

### scripts/screenshot_html.py

Main screenshot script with these features:
- **Flexible configuration**: CLI args, env vars, config file
- **Auto-output path**: Generates output filename if not specified
- **Full-page capture**: `full_page=True` by default
- **Customizable viewport**: Default 1920x1080
- **Wait strategies**: Multiple `wait_until` options
- **Timeout control**: Configurable timeout
- **URL support**: HTTP/HTTPS URLs
- **Local file support**: Automatic `file://` URI conversion
- **Proper error messages**: Clear installation instructions

### Sample config.json

Create a `config.json` file for reusable configurations:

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

## Examples

### Example 1: Simple local HTML

```bash
python scripts/screenshot_html.py index.html
# Output: index.png (auto-generated)
```

### Example 2: URL with custom output

```bash
python scripts/screenshot_html.py https://example.com example.png --no-full-page
```

### Example 3: Mobile viewport

```bash
python scripts/screenshot_html.py input.html mobile.png --viewport 375 667
```

### Example 4: Using config file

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

### Example 5: Environment variables for CI/CD

```bash
# In your CI pipeline
export SCREENSHOT_HTML_PATH=$CI_INPUT_FILE
export SCREENSHOT_OUTPUT_PATH=$CI_OUTPUT_FILE
export SCREENSHOT_FULL_PAGE=true

python scripts/screenshot_html.py
```

## Customization

To modify screenshot behavior, edit `scripts/screenshot_html.py`:
- Add new `wait_until` strategies
- Add mobile/tablet viewport presets
- Add support for multiple output formats (JPEG, WebP)
- Add screenshot element selection (CSS selectors)
