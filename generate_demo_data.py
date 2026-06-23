import csv
import random
import os
from datetime import datetime, timedelta
from faker import Faker

from src import ARTISTS

fake = Faker('ru_Ru')

ARTISTS =['Imagine Dragons', 'Taylor Swift','BTS', 'Ed Sheeran',  'Ariana Grande',
           'The Weeknd', 'Billie Eilish', 'Drake', 'Dua Lipa', 'Post Malone']

TRACKS_BY_ARTIST = {
    'Imagine Dragons': ['Radioactive', 'Demons', 'Believer', 'Thunder', 'Enemy'],
    'Taylor Swift': ['Love Story', 'Shake It Off', 'Blank Space', 'Cardigan', 'All Too Well'],
    'BTS': ['Dynamite', 'Butter', 'Not Today', 'Spring Day', 'DNA'],
    'Ed Sheeran': ['Shape of You', 'Perfect', 'Thinking Out Loud', 'Bad Habits', 'Photograph'],
    'Ariana Grande': ['7 Rings', 'Thank U Next', 'Break Free', 'Positions', 'No Tears Left to Cry'],
    'The Weeknd': ['Blinding Lights', 'Starboy', 'Save Your Tears', 'The Hills', 'Can\'t Feel My Face'],
    'Billie Eilish': ['Bad Guy', 'Therefore I Am', 'Happier Than Ever', 'Lovely', 'Ocean Eyes'],
    'Drake': ['God\'s Plan', 'Hotline Bling', 'In My Feelings', 'One Dance', 'Nice For What'],
    'Dua Lipa': ['Don\'t Start Now', 'Levitating', 'New Rules', 'Physical', 'Break My Heart'],
    'Post Malone': ['Circles', 'Rockstar', 'Sunflower', 'Better Now', 'Wow']
}

GENRES = ['Pop', 'Rock', 'Hip-Hop', 'R&B', 'K-pop', 'Indie', 'Electronic']

def generate_users(count=100):
    users = []
    for i in range(1, count + 1):
        users.append({
            'user_id': i,
            'username': fake.user_name(),
            'registration_date': fake.date_between(start_date='-2y', end_date='today'),
            'subscription_type': random.choices(['free', 'premium', 'family'], weights=[60, 30, 10])[0],
            'email': fake.email()
        })
    return users

def generate_tracks():
    tracks = []
    track_id = 1
    for artist, track_list in TRACKS_BY_ARTIST.items():
        for title in track_list:
            tracks.append({
                'track_id': track_id,
                'track_title': title,
                'artist_name': artist,
                'genre': random.choice(GENRES),
                'release_year': random.randint(2000, 2026)
            })
            track_id += 1
    return tracks

def generate_stream_logs(users, tracks, count=1000):
    logs = []
    log_id = 1
    end_date = datetime.now()
    start_date = end_date - timedelta(days=30)

    for _ in range(count):
        user = random.choice(users)
        track = random.choice(tracks)
        timestamp = fake.date_between(start_date=start_date, end_date=end_date)
        timestamp = datetime.combine(timestamp, fake.time_object())

        if random.random() < 0.05:
            playback_duration_sec = random.randint(1, 9)
        else:
            playback_duration_sec = random.randint(30, 300)

        device = random.choices(
            ['mobile', 'desktop', 'tv', 'tablet', 'unknown'],
            weights=[40, 30, 15, 10, 5]
        )[0]

        logs.append({
            'log_id': log_id,
            'user_id': user['user_id'],
            'track_id': track['track_id'],
            'timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S'),
            'playback_duration_sec': playback_duration_sec,
            'device_type': device
        })
        log_id += 1

    return logs

users = generate_users(100)
tracks = generate_tracks()
logs = generate_stream_logs(users, tracks, 1000)

os.makedirs('data', exist_ok=True)

with open('data/raw_streaming_logs.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['log_id', 'user_id', 'track_id', 'timestamp',
                                           'playback_duration_sec', 'device_type'])
    writer.writeheader()
    writer.writerows(logs)

print("данные готовы")
print(f"users: {len(users)}")
print(f"tracks: {len(tracks)}")
print(f"logs: {len(logs)}")
print(f"file: data/raw_streaming_logs.csv")


