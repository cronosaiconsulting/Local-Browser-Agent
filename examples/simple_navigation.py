"""Simple example of navigating to a URL using the browser agent API."""

import requests
import json

# API base URL (adjust if running on a different host/port)
API_URL = "http://localhost:8000"


def navigate_example():
    """Navigate to a URL and get page information."""
    print("=" * 50)
    print("Example: Navigate to a URL")
    print("=" * 50)

    # Endpoint
    url = f"{API_URL}/navigate"

    # Request payload
    payload = {
        "url": "https://example.com",
        "wait_until": "load"
    }

    print(f"\nNavigating to: {payload['url']}")

    # Make request
    response = requests.post(url, json=payload)

    # Print results
    if response.status_code == 200:
        data = response.json()
        print("\n✓ Navigation successful!")
        print(f"  URL: {data.get('url')}")
        print(f"  Title: {data.get('title')}")
        print(f"  Status Code: {data.get('status_code')}")
    else:
        print(f"\n✗ Error: {response.status_code}")
        print(response.json())


def extract_data_example():
    """Extract data from a webpage."""
    print("\n" + "=" * 50)
    print("Example: Extract data from a page")
    print("=" * 50)

    # Endpoint
    url = f"{API_URL}/extract"

    # Request payload - extract title and first paragraph
    payload = {
        "url": "https://example.com",
        "selectors": {
            "title": "h1",
            "paragraph": "p"
        },
        "wait_until": "load"
    }

    print(f"\nExtracting data from: {payload['url']}")

    # Make request
    response = requests.post(url, json=payload)

    # Print results
    if response.status_code == 200:
        data = response.json()
        if data.get('success'):
            print("\n✓ Data extraction successful!")
            print("\nExtracted data:")
            for key, value in data.get('data', {}).items():
                print(f"  {key}: {value}")
        else:
            print(f"\n✗ Extraction failed: {data.get('error')}")
    else:
        print(f"\n✗ Error: {response.status_code}")
        print(response.json())


def health_check():
    """Check if the API is healthy."""
    print("\n" + "=" * 50)
    print("Example: Health check")
    print("=" * 50)

    url = f"{API_URL}/health"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print("\n✓ API is healthy!")
        print(f"  Status: {data.get('status')}")
        print(f"  Version: {data.get('version')}")
        print(f"  Active sessions: {data.get('active_sessions')}")
    else:
        print(f"\n✗ API is not responding: {response.status_code}")


if __name__ == "__main__":
    try:
        # Run examples
        health_check()
        navigate_example()
        extract_data_example()

        print("\n" + "=" * 50)
        print("Examples completed!")
        print("=" * 50)
        print("\nFor more examples, check the API docs at:")
        print(f"{API_URL}/docs")
        print()

    except requests.exceptions.ConnectionError:
        print("\n✗ Error: Could not connect to the API.")
        print("Make sure the server is running on http://localhost:8000")
        print("\nTo start the server:")
        print("  python -m app.main")
        print("  OR")
        print("  docker-compose up")
