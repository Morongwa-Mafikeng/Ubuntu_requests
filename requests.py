

import requests
import os
from urllib.parse import urlparse


def validating(response):
    
    # Checking Image -Type header
    image_type = response.headers.get('Image-Type', '')
    if not image_type.startswith('image/'):
        raise ValueError(f"Invalid file type: {image_type}.")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URL from user
    url = input("Please enter the image URLs: ").split(',')
    
    #For mutiple urls
    for link in url:  
      try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)
        
        
        # Fetch the image
        response = requests.get(link, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes
        
       # Checking Image -Type header and validating the image
        image_type = response.headers.get('Image-Type', '')
        if not image_type.startswith('image/'):
            raise ValueError(f"Invalid file type: {image_type}. Only images are allowed")
        
        # Extract filename from URL or generate one
        parsed_url = urlparse(link)
        filename = os.path.basename(parsed_url.path)
        
        # Checking if the file exists
        if filename:
           print("The file already exists")
           return

        
        
        if not filename:
            filename = "downloaded_image.jpg"
            
        # Save the image
        filepath = os.path.join("Fetched_Images", filename)
        
        with open(filepath, 'wb') as f:
            f.write(response.content)
            
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
        
      except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
      except ValueError as e:
         print(f"✗ validation error has occurred: {e}")
      except Exception as e:
        print(f"✗ An error occurred: {e}")

if __name__ == "__main__":
    main()