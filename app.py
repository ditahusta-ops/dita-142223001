import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as ob

st.set_page_config(page_title="Retail Churn Dashboard", layout="wide")

st.title("📊 Dashboard Analisis Churn Pelanggan Ritel")
st.markdown("Dashboard ini digunakan untuk menganalisis data churn pelanggan berdasarkan dataset ritel yang diunggah.")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("dataset_churn_ritel.csv")
    return df

try:
    df = load_data()
except Exception as e:
    st.error(f"Gagal memuat data: {e}")
    st.stop()

# Sidebar Filters
st.sidebar.header("Filter Data")
kota_option = st.sidebar.multiselect("Pilih Kota:", options=df['Kota'].unique(), default=df['Kota'].unique())
gender_option = st.sidebar.multiselect("Pilih Jenis Kelamin:", options=df['Jenis_Kelamin'].unique(), default=df['Jenis_Kelamin'].unique())

filtered_df = df[df['Kota'].isin(kota_option) & df['Jenis_Kelamin'].isin(gender_option)]

# Summary Metrics
total_pelanggan = len(filtered_df)
churn_rate = (filtered_df['Churn'].sum() / total_pelanggan * 100) if total_pelanggan > 0 else 0
avg_spending = filtered_df['Total_Pengeluaran'].mean() if total_pelanggan > 0 else 0

col1, col2, col3 = st.columns(3)
col1.metric("Total Pelanggan", f"{total_pelanggan:,}")
col2.metric("Churn Rate", f"{churn_rate:.2f}%")
col3.metric("Rata-rata Pengeluaran", f"Rp {avg_spending:,.0f}")

st.markdown("---")

# Visualizations
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Distribusi Churn Pelanggan")
    churn_counts = filtered_df['Churn'].map({1: 'Churn', 0: 'Setia'}).value_counts().reset_index()
    churn_counts.columns = ['Status', 'Jumlah']
    fig_pie = px.pie(churn_counts, values='Jumlah', names='Status', color='Status',
                     color_discrete_map={'Churn': '#ef553b', 'Setia': '#636efa'}, hole=0.4)
    st.plotly_chart(fig_pie, use_container_width=True)

with col_right:
    st.subheader("Kategori Favorit vs Status Churn")
    fig_bar = px.histogram(filtered_df, x='Kategori_Favorit', color=filtered_df['Churn'].map({1: 'Churn', 0: 'Setia'}),
                           barmode='group', color_discrete_map={'Churn': '#ef553b', 'Setia': '#636efa'},
                           labels={'Kategori_Favorit': 'Kategori', 'count': 'Jumlah Pelanggan'})
    st.plotly_chart(fig_bar, use_container_width=True)

# Detailed Insights
st.subheader("Analisis Karakteristik Pelanggan")
col_ins1, col_ins2 = st.columns(2)

with col_ins1:
    st.markdown("**Hubungan Jumlah Komplain terhadap Churn**")
    fig_box = px.box(filtered_df, x=filtered_df['Churn'].map({1: 'Churn', 0: 'Setia'}), y='Jumlah_Komplain',
                     color=filtered_df['Churn'].map({1: 'Churn', 0: 'Setia'}),
                     color_discrete_map={'Churn': '#ef553b', 'Setia': '#636efa'})
    st.plotly_chart(fig_box, use_container_width=True)

with col_ins2:
    st.markdown("**Distribusi Usia Pelanggan**")
    fig_hist = px.histogram(filtered_df, x='Usia', color=filtered_df['Churn'].map({1: 'Churn', 0: 'Setia'}),
                            marginal="box", color_discrete_map={'Churn': '#ef553b', 'Setia': '#636efa'})
    st.plotly_chart(fig_hist, use_container_width=True)

# Data Table
if st.checkbox("Tampilkan Data Mentah (Filtered)"):
    st.dataframe(filtered_df)
