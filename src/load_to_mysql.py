import pandas as pd
import mysql.connector
from config import mysql_config
import random

def load_to_mysql():
    print("загрузка в mysql")

    try:
        conn = mysql.connector.connect(**mysql_config)
        cursor = conn.cursor()

        df = pd.read_csv('data/cleaned_streaming_logs.csv')
        print(f"загружены записи: {len(df)}")

        real_artists = [
            'The Weeknd', 'Taylor Swift', 'Drake', 'Bad Bunny', 'BTS',
            'Ed Sheeran', 'Ariana Grande', 'Justin Bieber', 'Billie Eilish',
            'Post Malone', 'Dua Lipa', 'Bruno Mars', 'Lady Gaga', 'Adele',
            'Kanye West', 'Eminem', 'Rihanna', 'Beyoncé', 'Shakira',
            'Coldplay', 'Imagine Dragons', 'Maroon 5', 'OneRepublic',
            'The Chainsmokers', 'Marshmello', 'Alan Walker', 'Kygo',
            'David Guetta', 'Calvin Harris', 'Zedd', 'Martin Garrix',
            'Armin van Buuren', 'Tiësto', 'Steve Aoki', 'Skrillex',
            'Nirvana', 'Metallica', 'Queen', 'Pink Floyd', 'The Beatles',
            'Led Zeppelin', 'The Rolling Stones', 'U2', 'Radiohead',
            'Pearl Jam', 'Foo Fighters', 'Linkin Park', 'Green Day',
            'Red Hot Chili Peppers', 'Guns N\' Roses', 'AC/DC',
            'The Police', 'The Who', 'The Doors', 'Jimi Hendrix',
            'Bob Marley', 'Eric Clapton', 'Elton John', 'Billy Joel',
            'Stevie Wonder', 'Prince', 'Michael Jackson', 'Whitney Houston'
        ]

        genres = ['Pop', 'Rock', 'Hip-Hop', 'Electronic', 'Jazz', 'Classical',
                  'R&B', 'Country', 'Metal', 'Alternative', 'Indie', 'Folk',
                  'Blues', 'Reggae', 'Punk', 'Soul', 'Funk', 'Disco']

        track_titles = [
            'Blinding Lights', 'Shape of You', 'Bad Guy', 'Levitating',
            'Stay', 'Peaches', 'Montero', 'Butter', 'Dynamite',
            'WAP', 'Drivers License', 'Positions', 'Mood', 'Therefore I Am',
            'Death Bed', 'Watermelon Sugar', 'Adore You', 'Falling',
            'Blinding Lights', 'Save Your Tears', 'In Your Eyes',
            'Starboy', 'The Hills', 'Can\'t Feel My Face',
            'Uptown Funk', '24K Magic', 'That\'s What I Like',
            'Shallow', 'Bad Romance', 'Poker Face', 'Just Dance',
            'Lose Yourself', 'Stan', 'The Real Slim Shady',
            'Smells Like Teen Spirit', 'Come As You Are', 'Lithium',
            'Bohemian Rhapsody', 'We Will Rock You', 'Another One Bites the Dust',
            'Hotel California', 'Stairway to Heaven', 'Comfortably Numb',
            'Yesterday', 'Hey Jude', 'Let It Be', 'Imagine'
        ]

        users_data = df[['user_id']].drop_duplicates()
        users_data['username'] = users_data['user_id'].apply(lambda x: f'user_{x}')
        users_data['registration_date'] = pd.Timestamp.now().date()
        users_data['subscription_type'] = 'free'
        users_data['email'] = users_data['user_id'].apply(lambda x: f'user_{x}@example.com')

        for _, row in users_data.iterrows():
            cursor.execute("""
                INSERT IGNORE INTO users (user_id, username, registration_date, subscription_type, email)
                VALUES (%s, %s, %s, %s, %s)
            """, (row['user_id'], row['username'], row['registration_date'],
                  row['subscription_type'], row['email']))

        tracks_data = df[['track_id']].drop_duplicates()

        tracks_data['track_title'] = [random.choice(track_titles) for _ in range(len(tracks_data))]

        tracks_data['artist_name'] = [random.choice(real_artists) for _ in range(len(tracks_data))]

        tracks_data['genre'] = [random.choice(genres) for _ in range(len(tracks_data))]

        tracks_data['release_year'] = [random.randint(2010, 2024) for _ in range(len(tracks_data))]

        for _, row in tracks_data.iterrows():
            cursor.execute("""
                INSERT IGNORE INTO tracks (track_id, track_title, artist_name, genre, release_year)
                VALUES (%s, %s, %s, %s, %s)
            """, (row['track_id'], row['track_title'], row['artist_name'],
                  row['genre'], row['release_year']))

        for _, row in df.iterrows():
            cursor.execute("""
                INSERT INTO stream_logs (user_id, track_id, timestamp, playback_duration_sec, device_type)
                VALUES (%s, %s, %s, %s, %s)
            """, (row['user_id'], row['track_id'], row['timestamp'],
                  row['playback_duration_sec'], row['device_type']))

        conn.commit()
        cursor.close()
        conn.close()

        print("загружены записи")
        print(f"загружено пользователей: {len(users_data)}")
        print(f"загружено треков: {len(tracks_data)}")
        print(f"загружено логов: {len(df)}")

        print("\nПримеры загруженных треков:")
        print(tracks_data[['track_title', 'artist_name', 'genre']].head(10).to_string(index=False))

        print("\nРаспределение жанров:")
        print(tracks_data['genre'].value_counts())

    except FileNotFoundError:
        print("ошибка: data/cleaned_streaming_logs.csv нету")
        print("сначала запустите: python src/data_cleaner.py")
    except Exception as e:
        print(f"ошибка: {e}")


if __name__ == '__main__':
    load_to_mysql()