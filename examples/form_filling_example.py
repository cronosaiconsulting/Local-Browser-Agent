"""Example of filling forms using the browser agent API."""

import requests
import json

# API base URL
API_URL = "http://localhost:8000"


def fill_form_example():
    """
    Example of filling a form on a webpage.

    Note: This is a demonstration. You'll need to adjust selectors
    for the actual website you're automating.
    """
    print("=" * 50)
    print("Example: Fill a form")
    print("=" * 50)

    # Endpoint
    endpoint = f"{API_URL}/fill-form"

    # Request payload
    # This example assumes a generic login form structure
    payload = {
        "url": "https://example.com/login",  # Replace with actual URL
        "fields": {
            "#username": "demo_user",          # CSS selector: value
            "#password": "demo_password",
            "#email": "user@example.com"
        },
        "submit_selector": "#submit-button",   # Optional: auto-submit after filling
        "timeout": 30000
    }

    print(f"\nFilling form at: {payload['url']}")
    print(f"Fields to fill: {len(payload['fields'])}")

    # Make request
    response = requests.post(endpoint, json=payload)

    # Process response
    if response.status_code == 200:
        data = response.json()

        if data.get('success'):
            print("\n✓ Form filled successfully!")
            print(f"  Final URL: {data.get('url')}")
            print(f"  Page title: {data.get('title')}")
        else:
            print(f"\n✗ Form fill failed: {data.get('error')}")
    else:
        print(f"\n✗ Error: {response.status_code}")
        print(response.json())


def click_element_example():
    """Example of clicking an element on a page."""
    print("\n" + "=" * 50)
    print("Example: Click an element")
    print("=" * 50)

    # Endpoint
    endpoint = f"{API_URL}/click"

    # Request payload
    payload = {
        "url": "https://example.com",
        "selector": "a",  # Click the first link
        "wait_for_selector": True,
        "timeout": 30000
    }

    print(f"\nClicking element on: {payload['url']}")
    print(f"Selector: {payload['selector']}")

    # Make request
    response = requests.post(endpoint, json=payload)

    # Process response
    if response.status_code == 200:
        data = response.json()

        if data.get('success'):
            print("\n✓ Element clicked successfully!")
            print(f"  Final URL: {data.get('url')}")
            print(f"  Page title: {data.get('title')}")
        else:
            print(f"\n✗ Click failed: {data.get('error')}")
    else:
        print(f"\n✗ Error: {response.status_code}")
        print(response.json())


def execute_javascript_example():
    """Example of executing JavaScript on a page."""
    print("\n" + "=" * 50)
    print("Example: Execute JavaScript")
    print("=" * 50)

    # Endpoint
    endpoint = f"{API_URL}/execute"

    # Request payload
    payload = {
        "url": "https://example.com",
        "script": "document.title",  # Get page title via JavaScript
        "timeout": 30000
    }

    print(f"\nExecuting JavaScript on: {payload['url']}")
    print(f"Script: {payload['script']}")

    # Make request
    response = requests.post(endpoint, json=payload)

    # Process response
    if response.status_code == 200:
        data = response.json()

        if data.get('success'):
            print("\n✓ Script executed successfully!")
            print(f"  Result: {data.get('result')}")
        else:
            print(f"\n✗ Script execution failed: {data.get('error')}")
    else:
        print(f"\n✗ Error: {response.status_code}")
        print(response.json())


if __name__ == "__main__":
    try:
        print("\nBrowser Agent - Form Interaction Examples")
        print("=" * 50)

        # Note: These examples use placeholder URLs
        # Adjust for your specific use case

        click_element_example()
        execute_javascript_example()

        # Uncomment to test form filling (needs valid form URL)
        # fill_form_example()

        print("\n" + "=" * 50)
        print("Examples completed!")
        print("=" * 50)
        print("\nNote: Adjust URLs and selectors for your specific use case.")
        print("Check the API docs for more details: http://localhost:8000/docs")
        print()

    except requests.exceptions.ConnectionError:
        print("\n✗ Error: Could not connect to the API.")
        print("Make sure the server is running on http://localhost:8000")
