import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def fetch_image():
    """
    Ubuntu-Inspired Image Fetcher
    Prompts user for an image URL, creates a directory if needed,
    and downloads the image with error handling and respect for the source.
    """
    print("=" * 60)
    print("UBUNTU IMAGE FETCHER")
    print('"I am because we are"')
    print("=" * 60)
    
    # Create directory for fetched images
    image_dir = "Fetched_Images"
    try:
        os.makedirs(image_dir, exist_ok=True)
        print(f"✓ Directory '{image_dir}' is ready for community sharing")
    except OSError as e:
        print(f"✗ Error creating directory: {e}")
        return
    
    # Get URL from user
    url = input("\nPlease enter the URL of the image to fetch: ").strip()
    
    if not url:
        print("No URL provided. Operation canceled.")
        return
    
    # Validate URL format
    if not url.startswith(('http://', 'https://')):
        print("Please provide a valid URL starting with http:// or https://")
        return
    
    print(f"\nAttempting to fetch image from: {url}")
    print("Respecting the source and connecting to the community...")
    
    try:
        # Send request with timeout and headers to be respectful
        headers = {
            'User-Agent': 'UbuntuImageFetcher/1.0 (Community Respectful Image Fetcher)'
        }
        response = requests.get(url, headers=headers, timeout=10)
        
        # Check for HTTP errors
        response.raise_for_status()
        
        # Check if content is an image
        content_type = response.headers.get('content-type', '')
        if 'image' not in content_type:
            print(f"✗ The URL does not appear to point to an image (Content-Type: {content_type})")
            return
        
        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        url_path = parsed_url.path
        filename = os.path.basename(url_path)
        
        if not filename:
            # No filename in URL, generate one
            extension = content_type.split('/')[-1]
            filename = f"ubuntu_image.{extension}"
        else:
            # Ensure the filename has an extension
            if '.' not in filename:
                extension = content_type.split('/')[-1]
                filename = f"{filename}.{extension}"
        
        # Ensure filename is safe
        filename = "".join(c for c in filename if c.isalnum() or c in (' ', '-', '_', '.')).rstrip()
        filepath = os.path.join(image_dir, filename)
        
        # Handle duplicate filenames
        counter = 1
        original_filepath = filepath
        while os.path.exists(filepath):
            name, ext = os.path.splitext(original_filepath)
            filepath = f"{name}_{counter}{ext}"
            counter += 1
        
        # Save the image
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        print(f"✓ Successfully fetched and saved image as: {filepath}")
        print("Thank you for participating in our community of sharing!")
        
    except requests.exceptions.Timeout:
        print("✗ Connection timed out. Please try again later.")
    except requests.exceptions.ConnectionError:
        print("✗ Connection error. Please check your internet connection.")
    except requests.exceptions.HTTPError as e:
        print(f"✗ HTTP Error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"✗ An error occurred: {e}")
    except IOError as e:
        print(f"✗ Error saving file: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()