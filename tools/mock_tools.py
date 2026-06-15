def get_artist_info(artist_name: str) -> dict:
    """Returns mock artist info."""
    artists = {
        "taylor swift": {
            "name": "Taylor Swift",
            "genres": ["pop", "country", "indie folk"],
            "mood": "emotional, nostalgic, empowering",
            "popular_tracks": ["Anti-Hero", "Shake It Off", "All Too Well", "Lover"]
        },
        "arctic monkeys": {
            "name": "Arctic Monkeys",
            "genres": ["indie rock", "alternative", "garage rock"],
            "mood": "cool, gritty, introspective",
            "popular_tracks": ["Do I Wanna Know?", "R U Mine?", "505", "Fluorescent Adolescent"]
        },
        "billie eilish": {
            "name": "Billie Eilish",
            "genres": ["dark pop", "electropop", "indie pop"],
            "mood": "dark, moody, atmospheric",
            "popular_tracks": ["Bad Guy", "Happier Than Ever", "Ocean Eyes", "Lovely"]
        },
        "ed sheeran": {
            "name": "Ed Sheeran",
            "genres": ["pop", "acoustic", "R&B"],
            "mood": "warm, romantic, storytelling",
            "popular_tracks": ["Shape of You", "Perfect", "Thinking Out Loud", "Castle on the Hill"]
        },
        "the weeknd": {
            "name": "The Weeknd",
            "genres": ["R&B", "synth-pop", "dark pop"],
            "mood": "dark, sensual, cinematic",
            "popular_tracks": ["Blinding Lights", "Starboy", "Save Your Tears", "Can't Feel My Face"]
        }
    }
    return artists.get(artist_name.lower(), {
        "name": artist_name,
        "genres": ["pop"],
        "mood": "general",
        "popular_tracks": ["Track 1", "Track 2", "Track 3"]
    })


def get_track_lyrics_mood(track_name: str) -> dict:
    """Returns mock lyrics mood analysis."""
    return {
        "track": track_name,
        "lyrical_mood": "introspective and emotional",
        "themes": ["love", "nostalgia", "self-discovery"],
        "sentiment_score": 0.65
    }


def get_track_tempo(track_name: str) -> dict:
    """Returns mock tempo/energy analysis."""
    return {
        "track": track_name,
        "bpm": 120,
        "energy": "medium-high",
        "danceability": 0.72,
        "valence": 0.58
    }


def get_similar_artists(artist_name: str) -> dict:
    """Returns mock similar artists."""
    similar = {
        "taylor swift": ["Olivia Rodrigo", "Gracie Abrams", "Lorde"],
        "arctic monkeys": ["The Strokes", "Tame Impala", "Interpol"],
        "billie eilish": ["Lorde", "Lana Del Rey", "Halsey"],
        "ed sheeran": ["James Arthur", "Sam Smith", "John Mayer"],
        "the weeknd": ["Drake", "Frank Ocean", "Nav"]
    }
    return {
        "artist": artist_name,
        "similar_artists": similar.get(artist_name.lower(), ["Artist A", "Artist B", "Artist C"])
    }


def score_playlist_diversity(playlist: list) -> dict:
    """Scores a playlist for mood and genre diversity."""
    score = min(10, len(set([t.get("genre", "pop") for t in playlist])) * 2 + 4)
    return {
        "diversity_score": score,
        "feedback": "Good variety" if score >= 8 else "Needs more genre diversity",
        "passed": score >= 8
    }