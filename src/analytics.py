import mysql.connector
import pandas as pd
from config import mysql_config

def get_mysql_connection():
    return mysql.connector.connect(**mysql_config)

def run_analytics():
    conn = get_mysql_connection()

    print("аналитика 5 запросов")

    print("\n1. топ-10 треков за текущий месяц:")
    query1 = """
        SELECT
            t.track_title,
            t.artist_name,
            COUNT(*) AS play_count
        FROM stream_logs sl
        JOIN tracks t ON sl.track_id = t.track_id
        WHERE MONTH(sl.timestamp) = MONTH(CURDATE())
          AND YEAR(sl.timestamp) = YEAR(CURDATE())
        GROUP BY sl.track_id, t.track_title, t.artist_name
        ORDER BY play_count DESC
        LIMIT 10;
    """
    df1 = pd.read_sql(query1, conn)
    print(df1.to_string(index=False))

    print("\n2. общее время прослушивания по артистам:")
    query2 = """
        SELECT
            t.artist_name,
            SUM(sl.playback_duration_sec) AS total_seconds,
            ROUND(SUM(sl.playback_duration_sec) / 3600, 2) AS total_hours,
            COUNT(*) AS play_count
        FROM stream_logs sl
        JOIN tracks t ON sl.track_id = t.track_id
        GROUP BY t.artist_name
        ORDER BY total_seconds DESC
        LIMIT 10;
    """
    df2 = pd.read_sql(query2, conn)
    print(df2.to_string(index=False))

    print("\n3. часы пиковой активности:")
    query3 = """
        SELECT
            HOUR(timestamp) AS hour,
            COUNT(*) AS activity_count,
            ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM stream_logs), 2) AS percentage
        FROM stream_logs
        GROUP BY HOUR(timestamp)
        ORDER BY activity_count DESC
        LIMIT 5;
    """
    df3 = pd.read_sql(query3, conn)
    print(df3.to_string(index=False))

    print("\n4. уникальные пользователи по дням недели:")
    query4 = """
        SELECT
            DAYNAME(timestamp) AS day_of_week,
            COUNT(DISTINCT user_id) AS unique_users,
            ROUND(COUNT(DISTINCT user_id) * 100.0 / (
                SELECT COUNT(DISTINCT user_id) FROM stream_logs
            ), 2) AS retention_rate
        FROM stream_logs
        WHERE timestamp >= DATE_SUB(CURDATE(), INTERVAL 7 DAY)
        GROUP BY DAYNAME(timestamp)
        ORDER BY day_of_week;
    """
    df4 = pd.read_sql(query4, conn)
    print(df4.to_string(index=False))

    print("\n5. средняя длительность прослушивания по устройству:")
    query5 = """
        SELECT
            device_type,
            COUNT(*) AS play_count,
            ROUND(AVG(playback_duration_sec), 2) AS avg_duration_sec,
            ROUND(AVG(playback_duration_sec) / 60, 2) AS avg_duration_min
        FROM stream_logs
        GROUP BY device_type
        ORDER BY avg_duration_sec DESC;
    """
    df5 = pd.read_sql(query5, conn)
    print(df5.to_string(index=False))

    conn.close()

    print("аналитика закончена")

if __name__ == '__main__':
    run_analytics()