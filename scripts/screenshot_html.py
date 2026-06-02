#!/usr/bin/env python3
"""
HTML to PNG Screenshot Tool using Playwright
Captures full-page screenshots of local HTML files or URLs
Supports flexible input/output via CLI arguments, environment variables, or config file
"""

import sys
import os
import json
from pathlib import Path
from typing import Optional, Dict, Any

def load_config(config_path: Optional[str] = None) -> Dict[str, Any]:
    """
    Load configuration from file or environment variables
    
    Priority (highest to lowest):
    1. CLI arguments
    2. Environment variables
    3. Config file (config.json)
    """
    config = {}
    
    # Load from config file
    if config_path is None:
        config_path = os.getenv("SCREENSHOT_CONFIG", "config.json")
    
    if os.path.exists(config_path):
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
    
    # Override with environment variables
    env_mapping = {
        "SCREENSHOT_HTML_PATH": "html_path",
        "SCREENSHOT_OUTPUT_PATH": "output_path",
        "SCREENSHOT_VIEWPORT_WIDTH": "viewport_width",
        "SCREENSHOT_VIEWPORT_HEIGHT": "viewport_height",
        "SCREENSHOT_FULL_PAGE": "full_page",
        "SCREENSHOT_WAIT_UNTIL": "wait_until",
        "SCREENSHOT_TIMEOUT": "timeout",
    }
    
    for env_key, config_key in env_mapping.items():
        if env_key in os.environ:
            value = os.environ[env_key]
            # Type conversion
            if config_key in ["viewport_width", "viewport_height", "timeout"]:
                config[config_key] = int(value)
            elif config_key == "full_page":
                config[config_key] = value.lower() in ("true", "1", "yes")
            else:
                config[config_key] = value
    
    return config

def take_screenshot(
    html_path: Optional[str] = None,
    output_path: Optional[str] = None,
    viewport_width: int = 1920,
    viewport_height: int = 1080,
    full_page: bool = True,
    wait_until: str = "networkidle",
    timeout: int = 30000,
    config_file: Optional[str] = None
) -> bool:
    """
    Take a screenshot of an HTML file or URL
    
    Args:
        html_path: Path or URL to capture (supports file://, http://, https://)
        output_path: Path to save the screenshot
        viewport_width: Browser viewport width (default: 1920)
        viewport_height: Browser viewport height (default: 1080)
        full_page: Capture full page (default: True)
        wait_until: When to consider page loaded (default: "networkidle")
                    Options: "load", "domcontentloaded", "networkidle", "commit"
        timeout: Maximum wait time in milliseconds (default: 30000)
        config_file: Path to JSON config file (optional)
    
    Returns:
        bool: True if successful, False otherwise
    """
    # Load configuration
    config = load_config(config_file)
    
    # Merge parameters (CLI > env > config file)
    html_path = html_path or config.get("html_path")
    output_path = output_path or config.get("output_path")
    viewport_width = viewport_width or config.get("viewport_width", 1920)
    viewport_height = viewport_height or config.get("viewport_height", 1080)
    full_page = full_page if full_page is not None else config.get("full_page", True)
    wait_until = wait_until or config.get("wait_until", "networkidle")
    timeout = timeout or config.get("timeout", 30000)
    
    # Validate required parameters
    if not html_path:
        print("Error: html_path is required")
        return False
    
    if not output_path:
        # Auto-generate output path
        if html_path.startswith(("http://", "https://")):
            from urllib.parse import urlparse
            parsed = urlparse(html_path)
            output_path = f"{parsed.netloc.replace('.', '_')}.png"
        else:
            output_path = str(Path(html_path).with_suffix(".png"))
        print(f"Auto-generated output path: {output_path}")
    
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Error: playwright is not installed")
        print("Install with: pip install playwright")
        print("Then run: playwright install chromium")
        return False
    
    # Convert to file:// URL if it's a local path
    if not html_path.startswith(("http://", "https://", "file://")):
        html_path = Path(html_path).resolve().as_uri()
    
    # Ensure output directory exists
    output_dir = Path(output_path).parent
    output_dir.mkdir(parents=True, exist_ok=True)
    
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(
            viewport={"width": viewport_width, "height": viewport_height}
        )
        
        print(f"Loading: {html_path}")
        page.goto(html_path, wait_until=wait_until, timeout=timeout)
        
        print(f"Taking screenshot: {output_path}")
        page.screenshot(
            path=output_path,
            full_page=full_page
        )
        
        browser.close()
        
        print(f"✅ Screenshot saved: {output_path}")
        return True

def main():
    """CLI entry point with flexible argument parsing"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="HTML to PNG Screenshot Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic usage
  python screenshot_html.py input.html output.png
  
  # With custom viewport
  python screenshot_html.py input.html output.png --viewport 1920 1080
  
  # Capture only visible area
  python screenshot_html.py input.html output.png --no-full-page
  
  # Use config file
  python screenshot_html.py --config config.json
  
  # Use environment variables
  export SCREENSHOT_HTML_PATH=input.html
  export SCREENSHOT_OUTPUT_PATH=output.png
  python screenshot_html.py
  
Environment Variables:
  SCREENSHOT_HTML_PATH       - Path or URL to capture
  SCREENSHOT_OUTPUT_PATH     - Output file path
  SCREENSHOT_VIEWPORT_WIDTH  - Viewport width (default: 1920)
  SCREENSHOT_VIEWPORT_HEIGHT - Viewport height (default: 1080)
  SCREENSHOT_FULL_PAGE       - Full page capture (default: true)
  SCREENSHOT_WAIT_UNTIL      - Wait condition (default: networkidle)
  SCREENSHOT_TIMEOUT         - Timeout in ms (default: 30000)
  SCREENSHOT_CONFIG          - Path to config file (default: config.json)
        """
    )
    
    # Positional arguments (for simple usage)
    parser.add_argument("html_path_pos", nargs="?", help="HTML file or URL to capture")
    parser.add_argument("output_path_pos", nargs="?", help="Output PNG file path")
    
    # Optional arguments (for flexible usage)
    parser.add_argument("--html-path", "--input", "-i", help="HTML file or URL to capture")
    parser.add_argument("--output-path", "--output", "-o", help="Output PNG file path")
    parser.add_argument("--viewport", type=int, nargs=2, metavar=("WIDTH", "HEIGHT"),
                        help="Viewport size (default: 1920 1080)")
    parser.add_argument("--full-page", action="store_true", default=True,
                        help="Capture full page (default: True)")
    parser.add_argument("--no-full-page", action="store_false", dest="full_page",
                        help="Capture only visible area")
    parser.add_argument("--wait-until", choices=["load", "domcontentloaded", "networkidle", "commit"],
                        default="networkidle", help="Wait condition (default: networkidle)")
    parser.add_argument("--timeout", type=int, default=30000,
                        help="Timeout in milliseconds (default: 30000)")
    parser.add_argument("--config", help="Path to JSON config file")
    
    args = parser.parse_args()
    
    # Determine html_path and output_path
    html_path = args.html_path or args.html_path_pos
    output_path = args.output_path or args.output_path_pos
    
    # Parse viewport
    viewport_width = args.viewport[0] if args.viewport else 1920
    viewport_height = args.viewport[1] if args.viewport else 1080
    
    # Call the main function
    success = take_screenshot(
        html_path=html_path,
        output_path=output_path,
        viewport_width=viewport_width,
        viewport_height=viewport_height,
        full_page=args.full_page,
        wait_until=args.wait_until,
        timeout=args.timeout,
        config_file=args.config
    )
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
