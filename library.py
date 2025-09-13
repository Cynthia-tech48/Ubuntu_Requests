import os
import requests
from urllib.parse import urlparse
import uuid

# Create folder to store fetched images
folder_name = "Fetched_Images"
os.makedirs(folder_name, exist_ok=True)

def fetch_image():
    try:
        # Prompt the user for the image URL
        url = input("Enter the URL of the image to fetch: ").strip()
        if not url:
            print("No URL entered. Exiting.")
            return
        
        # Fetch the image from the web
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Check for HTTP errors

        # Extract filename from URL or generate a unique one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Save the image in binary mode
        filepath = os.path.join(folder_name, filename)
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        print(f"Image successfully saved as: {filepath}")

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("Failed to connect. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("The request timed out.")
    except requests.exceptions.RequestException as err:
        print(f"An error occurred: {err}")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    fetch_image()
