import requests
import time
import sys
import json

# Retrieves dict containing client id and secret
def get_client_info():
    with open("search/client_info.json") as f:
        dict = json.load(f)
    return dict

# Save client info to variables
client_dict = get_client_info()
client_id = client_dict["client_id"]
client_secret = client_dict["client_secret"]

# Returns dict of token information from JSON file
def get_token_info():
    # Try...except for in case api_info.json does not exist
    try:
        with open("search/api_info.json", "r") as f:
            dict = json.load(f)
        return dict
    except:
        refresh_API_token(client_id, client_secret)
        return get_token_info()

# token information
def retrieve_token_info():
    global access_token, token_expiry_time
    token_dict = get_token_info()
    access_token = token_dict["token"]
    token_expiry_time = token_dict["expiry_time"]

# Get a new API token
def refresh_API_token(id, secret):
    global access_token, token_expiry_time
    # Build url and make request to API
    url = f"https://id.twitch.tv/oauth2/token?client_id={id}&client_secret={secret}&grant_type=client_credentials"
    response = requests.post(url)
    # Check if request was successful
    if response.status_code != 200:
        print(response.json())
        print(f'Error {response.status_code}: Failed to request token from IGDB')
        sys.exit()
    # Get token and expiry time from request
    info = response.json()
    access_token = info['access_token']
    expires_in = info['expires_in']
    # Find when token expires
    token_expiry_time = find_expiry_time(expires_in)
    # Save to JSON file
    write_token_info(access_token, token_expiry_time)

# Writes information regarding the token to a JSON file
# So you don't need to generate a new token every time you run the program.
def write_token_info(token, expiry_time):
    dict = {"token": token, "expiry_time": expiry_time}
    with open("search/api_info.json", "w") as f:
        json.dump(dict, f)

# Returns when a token is valid until given the seconds until the it expires 
def find_expiry_time(expires_in):
    # Get current time (int cast to discard decimals (milliseconds/microseconds))
    current_time = int(time.time()) # current time in seconds
    # Add seconds until expiry (-30 secs for safety)
    expiry_time = current_time + expires_in - 30 
    return expiry_time

# Returns True when token is validated
def ensure_token_validity():
    global token_expiry_time, client_id, client_secret
    # if token has expired then generate a new one
    if int(time.time()) > token_expiry_time:
        refresh_API_token(client_id, client_secret)

# Returns token (so you can get token in other files)
def get_token():
    global access_token
    return access_token

def make_api_request(url, query):
    try:
        ensure_token_validity()
        # Make API request
        response = requests.post(url, headers=headers, data=query)
        # Raise exception to get picked up by try...except block
        response.raise_for_status() 
        # Turn result into list of dicts
        results = response.json()
        # Write every api request 
        with open("search/info.txt", 'w') as f:
            for game_dict in list(results):
            # create dict to dump to json file
                f.write(str(game_dict))
                f.write("\n\n")
        return results
    # Manages all exceptions and prints whatever the exception was
    except requests.exceptions.RequestException as e:
        print(f"An error ocurred: {e}")
        return None

retrieve_token_info()  
# headers for api request
headers = {
    'Client-ID': client_id,
    'Authorization': f'Bearer {access_token}',
    'Content-Type': 'text/plain',             # Specify that the body is plain text
    'Accept': 'application/json'              # Specify that we want a JSON response
}