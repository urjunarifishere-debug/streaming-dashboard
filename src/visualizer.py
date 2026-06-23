import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px
from config import mysql_config

st.set_page_config(page_title="Streaming Analytics", layout="wide")

st.title("Стриминг сервисі - Аналитикалық Дашборд")
st.markdown("---")

@st.cache_data
def load_data():
    conn = mysql.connector.connect(**mysql_config)
    logs = pd.read_sql("""
        SELECT
            sl.*,
            t.track_title,
            t.artist_name,
            t.genre,
            HOUR(sl.timestamp) AS hour
        FROM stream_logs sl
        JOIN tracks t ON sl.track_id = t.track_id
    """, conn)
    conn.close()
    return logs

data = load_data()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("всего прослушиваний", len(data))

with col2:
    st.metric("уникальных пользователей", data['user_id'].nunique())

with col3:
    st.metric("уникальных треков", data['track_id'].nunique())

with col4:
    st.metric("средняя длительность", f"{data['playback_duration_sec'].mean():.0f} сек")

st.markdown("---")

st.subheader("топ-10 артистов по количеству прослушиваний")
top_artists = data.groupby('artist_name').size().reset_index(name='count')
top_artists = top_artists.sort_values('count', ascending=False).head(10)

fig1 = px.bar(top_artists,
              x='artist_name',
              y='count',
              color='artist_name',
              title='Топ-10 артистов',
              labels={'artist_name': 'Артист', 'count': 'количество прослушиваний'})
st.plotly_chart(fig1, use_container_width=True)

st.subheader("активность пользователей по часам")
hourly = data.groupby('hour').size().reset_index(name='count')
hourly['hour_label'] = hourly['hour'].apply(lambda x: f"{x:02d}:00")

fig2 = px.line(hourly,
               x='hour_label',
               y='count',
               title='распределение активности по часам',
               labels={'hour_label': 'час', 'count': 'количество прослушиваний'},
               markers=True)
st.plotly_chart(fig2, use_container_width=True)

st.subheader("распределение по типам устройств")
device_dist = data['device_type'].value_counts().reset_index()
device_dist.columns = ['устройство', 'количество']

fig3 = px.pie(device_dist,
              values='количество',
              names='устройство',
              title='распределение по устройствам',
              color_discrete_sequence=px.colors.sequential.Blues_r)
st.plotly_chart(fig3, use_container_width=True)

st.subheader("средняя длительность по жанрам")
genre_duration = data.groupby('genre')['playback_duration_sec'].mean().reset_index()
genre_duration.columns = ['жанр', 'средняя длительность (сек)']
genre_duration = genre_duration.sort_values('средняя длительность (сек)', ascending=False)

fig4 = px.bar(genre_duration,
              x='жанр',
              y='средняя длительность (сек)',
              color='жанр',
              title='средняя длительность прослушивания по жанрам')
st.plotly_chart(fig4, use_container_width=True)

st.markdown("---")
st.caption(f"данные обновлены: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M')}")