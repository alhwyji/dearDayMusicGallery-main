"""
Demo audio features for testing when Spotify app is in Development mode.
This provides sample data to demonstrate the app functionality.
"""

import pandas as pd
import numpy as np

# Sample audio features for different music styles
DEMO_FEATURES = {
    'energetic_pop': {
        'acousticness': 0.15,
        'danceability': 0.85,
        'energy': 0.92,
        'instrumentalness': 0.02,
        'liveness': 0.12,
        'speechiness': 0.08,
        'valence': 0.88,
        'tempo': 128,
        'loudness': -5.2,
        'key': 7,
        'mode': 1,
        'time_signature': 4
    },
    'calm_acoustic': {
        'acousticness': 0.85,
        'danceability': 0.35,
        'energy': 0.28,
        'instrumentalness': 0.15,
        'liveness': 0.10,
        'speechiness': 0.05,
        'valence': 0.62,
        'tempo': 92,
        'loudness': -8.5,
        'key': 0,
        'mode': 1,
        'time_signature': 4
    },
    'hip_hop': {
        'acousticness': 0.08,
        'danceability': 0.78,
        'energy': 0.68,
        'instrumentalness': 0.05,
        'liveness': 0.20,
        'speechiness': 0.25,
        'valence': 0.65,
        'tempo': 95,
        'loudness': -6.2,
        'key': 1,
        'mode': 1,
        'time_signature': 4
    },
    'sad_ballad': {
        'acousticness': 0.72,
        'danceability': 0.32,
        'energy': 0.35,
        'instrumentalness': 0.20,
        'liveness': 0.08,
        'speechiness': 0.04,
        'valence': 0.28,
        'tempo': 68,
        'loudness': -10.5,
        'key': 5,
        'mode': 0,
        'time_signature': 4
    },
    'electronic_dance': {
        'acousticness': 0.02,
        'danceability': 0.95,
        'energy': 0.96,
        'instrumentalness': 0.85,
        'liveness': 0.15,
        'speechiness': 0.02,
        'valence': 0.80,
        'tempo': 132,
        'loudness': -3.5,
        'key': 0,
        'mode': 1,
        'time_signature': 4
    }
}

def get_demo_features(style='energetic_pop'):
    """
    Get demo audio features for a specified music style.
    
    Args:
        style: One of 'energetic_pop', 'calm_acoustic', 'hip_hop', 'sad_ballad', 'electronic_dance'
    
    Returns:
        DataFrame with audio features
    """
    features = DEMO_FEATURES.get(style, DEMO_FEATURES['energetic_pop'])
    df = pd.DataFrame([features])
    return df

def get_all_demo_styles():
    """Return list of available demo styles."""
    return list(DEMO_FEATURES.keys())

def create_demo_dataframe():
    """Create a dataframe with core features for visualization."""
    df = pd.DataFrame([DEMO_FEATURES['energetic_pop']])
    return df.loc[:, ['acousticness', 'danceability', 'energy', 'instrumentalness', 'liveness', 'speechiness', 'valence']]
