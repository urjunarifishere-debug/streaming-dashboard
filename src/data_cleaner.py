import pandas as pd
from datetime import datetime

def clean_data(input_file='data/raw_streaming_logs.csv',
               output_file='data/cleaned_streaming_logs.csv'):
    print("начало очистки данных")

    df = pd.read_csv(input_file)
    print(f"загружено: {len(df)}")

    initial_count = len(df)
    df = df[df['playback_duration_sec'] >= 10]
    removed_short = initial_count - len(df)
    print(f"Удалено меньше 10 сек: {removed_short}")

    df['device_type'] = df['device_type'].fillna('unknown')
    df['device_type'] = df['device_type'].replace('', 'unknown')

    df['timestamp'] = pd.to_datetime(df['timestamp'])
    future_count = len(df[df['timestamp'] > datetime.now()])
    df = df[df['timestamp'] <= datetime.now()]
    print(f"удалены записи с будущими датами: {future_count}")

    initial_count = len(df)
    df = df.drop_duplicates(subset=['user_id', 'track_id', 'timestamp'])
    removed_duplicates = initial_count - len(df)
    print(f"удалены дубликаты: {removed_duplicates}")

    df['hour'] = df['timestamp'].dt.hour
    df['day_of_week'] = df['timestamp'].dt.day_name()
    df['date'] = df['timestamp'].dt.date

    df.to_csv(output_file, index=False, encoding='utf-8')

    print(f"итоговое количество записей: {len(df)}")
    print(f"сохранено: {output_file}")

    return df


if __name__ == '__main__':
    clean_data()