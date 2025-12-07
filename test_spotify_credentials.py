import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv

load_dotenv()

SPOTIPY_CLIENT_ID = os.environ.get('SPOTIPY_CLIENT_ID')
SPOTIPY_CLIENT_SECRET = os.environ.get('SPOTIPY_CLIENT_SECRET')

print(f"Client ID: {SPOTIPY_CLIENT_ID}")
print(f"Client Secret: {repr(SPOTIPY_CLIENT_SECRET)}")

if not SPOTIPY_CLIENT_ID or not SPOTIPY_CLIENT_SECRET:
    print("Error: Missing credentials in .env file")
else:
    try:
        auth_manager = SpotifyClientCredentials(client_id=SPOTIPY_CLIENT_ID, client_secret=SPOTIPY_CLIENT_SECRET)
        print("Access token:", auth_manager.get_access_token())
        sp = spotipy.Spotify(auth_manager=auth_manager)

        # Test with search
        results = sp.search(q='track:Shape of You', type='track', limit=1)
        print("Search success:", results['tracks']['items'][0]['name'] if results['tracks']['items'] else 'None')

        # Test with a known track ID
        track_id = '4iV5W9uYEdYUVa79Axb7Rh'  # Shape of You by Ed Sheeran
        features = sp.audio_features([track_id])
        print("Success: Credentials are valid")
        print(f"Audio features for track {track_id}: {features[0] if features else 'None'}")
    except Exception as e:
        print(f"Error: {e}")
