import requests

api_key = "YOUR_API_KEY"  # Replace with your actual API key
url = f"https://maps.googleapis.com/maps/api/geocode/json?address=Rexburg+ID&key={api_key}"

try:
    response = requests.get(url)
    response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)

    data = response.json()

    if data["status"] == "OK":
        print(data)  # Print the JSON response if the request was successful
    else:
        print(f"API Error: {data['status']}")
        if 'error_message' in data:
            print(f"Error Message: {data['error_message']}")

except requests.exceptions.RequestException as e:
    print(f"Request Error: {e}")
except ValueError as e: # Catch json decode errors.
    print(f"JSON Decode Error: {e}")