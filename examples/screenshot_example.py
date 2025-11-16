"""Example of taking screenshots using the browser agent API."""

import requests
import base64
from pathlib import Path

# API base URL
API_URL = "http://localhost:8000"


def take_screenshot(url: str, filename: str = "screenshot.png", full_page: bool = False):
    """
    Take a screenshot of a URL and save it to a file.

    Args:
        url: The URL to screenshot
        filename: Output filename for the screenshot
        full_page: Whether to capture the full page or just viewport
    """
    print("=" * 50)
    print(f"Taking screenshot of: {url}")
    print("=" * 50)

    # Endpoint
    endpoint = f"{API_URL}/screenshot"

    # Request payload
    payload = {
        "url": url,
        "full_page": full_page,
        "wait_until": "load",
        "viewport_width": 1920,
        "viewport_height": 1080
    }

    print(f"\nSettings:")
    print(f"  Full page: {full_page}")
    print(f"  Viewport: {payload['viewport_width']}x{payload['viewport_height']}")

    # Make request
    print("\nCapturing screenshot...")
    response = requests.post(endpoint, json=payload)

    # Process response
    if response.status_code == 200:
        data = response.json()

        if data.get('success') and data.get('screenshot'):
            # Decode base64 screenshot
            screenshot_data = base64.b64decode(data['screenshot'])

            # Save to file
            output_path = Path(filename)
            output_path.write_bytes(screenshot_data)

            print(f"\n✓ Screenshot saved to: {output_path.absolute()}")
            print(f"  File size: {len(screenshot_data) / 1024:.2f} KB")
        else:
            print(f"\n✗ Screenshot failed: {data.get('error')}")
    else:
        print(f"\n✗ Error: {response.status_code}")
        print(response.json())


def take_multiple_screenshots():
    """Take screenshots of multiple websites."""
    sites = [
        ("https://example.com", "example.png", False),
        ("https://www.wikipedia.org", "wikipedia.png", False),
        ("https://github.com", "github_full.png", True),
    ]

    for url, filename, full_page in sites:
        try:
            take_screenshot(url, filename, full_page)
            print()
        except Exception as e:
            print(f"\n✗ Error taking screenshot of {url}: {e}")
            print()


if __name__ == "__main__":
    try:
        # Example 1: Single screenshot
        print("Example 1: Single screenshot")
        take_screenshot("https://example.com", "example_screenshot.png", full_page=False)

        print("\n" + "=" * 50)
        print()

        # Example 2: Full page screenshot
        print("Example 2: Full page screenshot")
        take_screenshot("https://example.com", "example_fullpage.png", full_page=True)

        print("\n" + "=" * 50)
        print("\nScreenshots saved successfully!")
        print("=" * 50)

    except requests.exceptions.ConnectionError:
        print("\n✗ Error: Could not connect to the API.")
        print("Make sure the server is running on http://localhost:8000")
        print("\nTo start the server:")
        print("  python -m app.main")
        print("  OR")
        print("  docker-compose up")
