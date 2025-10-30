import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
from datetime import datetime


df = pd.read_csv('customer_support_tickets.csv')


df_cleaned = df.drop_duplicates().dropna(subset=['Ticket Status'])


if 'Ticket Type' in df_cleaned.columns:
    df_cleaned['Ticket Type'] = df_cleaned['Ticket Type'].str.strip().str.lower()


if 'Date of Purchase' in df_cleaned.columns and 'First Response Time' in df_cleaned.columns:
    df_cleaned['Date of Purchase'] = pd.to_datetime(df_cleaned['Date of Purchase'], errors='coerce')
    df_cleaned['First Response Time'] = pd.to_datetime(df_cleaned['First Response Time'], errors='coerce')
    df_cleaned['Ticket Age'] = (df_cleaned['First Response Time'] - df_cleaned['Date of Purchase']).dt.days
    df_cleaned = df_cleaned.dropna(subset=['Ticket Age'])


st.set_page_config(page_title="Customer Support Dashboard", layout="wide")


st.title("📊 Support Management")
st.write("""
Welcome to the Customer Support Dashboard!  
Explore key metrics, trends, and visualizations to gain insights into customer support operations.
""")


with st.expander("🔍 View Raw Data"):
    st.write(df_cleaned)


st.subheader("📈 Key Analytics")


total_tickets = len(df_cleaned)


if 'Ticket Type' in df_cleaned.columns:
    top_ticket_type = df_cleaned['Ticket Type'].value_counts().idxmax()


if 'Ticket Status' in df_cleaned.columns:
    resolved_tickets = df_cleaned[df_cleaned['Ticket Status'].str.lower() == 'closed'].shape[0]
    resolved_percentage = (resolved_tickets / total_tickets) * 100


if 'Customer Satisfaction Rating' in df_cleaned.columns:
    avg_satisfaction = df_cleaned['Customer Satisfaction Rating'].mean()


if 'Ticket Priority' in df_cleaned.columns:
    priority_counts = df_cleaned['Ticket Priority'].value_counts(normalize=True) * 100


if 'Ticket Age' in df_cleaned.columns:
    avg_ticket_age = df_cleaned['Ticket Age'].mean()


if 'Customer Gender' in df_cleaned.columns:
    top_gender = df_cleaned['Customer Gender'].value_counts().idxmax()


if 'Ticket Channel' in df_cleaned.columns:
    channel_counts = df_cleaned['Ticket Channel'].value_counts()


analytics_data = {
    "Metric": ["Total Number of Tickets", "Most Common Ticket Type", "Resolved Tickets", 
               "Average Customer Satisfaction", "Ticket Priority Distribution", 
               "Average Ticket Age (days)", "Most Common Customer Gender", "Tickets by Channel"],
    "Value": [total_tickets, top_ticket_type, f"{resolved_tickets} ({resolved_percentage:.2f}%)",
              f"{avg_satisfaction:.2f}/5", 
              ", ".join([f"{priority}: {priority_counts[priority]:.2f}%" for priority in priority_counts.index]),
              f"{avg_ticket_age:.2f}", top_gender, ", ".join([f"{channel}: {count} tickets" for channel, count in channel_counts.items()])]
}


st.table(analytics_data)

# Visualizations
st.subheader("📊 Visualizations")


col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Ticket Type Distribution (Bar Chart)")
    if 'Ticket Type' in df_cleaned.columns:
        fig_bar, ax_bar = plt.subplots(figsize=(8, 5))
        df_cleaned['Ticket Type'].value_counts().plot(kind='bar', color='skyblue', edgecolor='black', ax=ax_bar)
        ax_bar.set_title('Distribution of Ticket Types', fontsize=14, fontweight='bold')
        ax_bar.set_xlabel('Ticket Type', fontsize=12)
        ax_bar.set_ylabel('Count', fontsize=12)
        st.pyplot(fig_bar)


with col2:
    st.subheader("📊 Ticket Type Distribution (Pie Chart)")
    if 'Ticket Type' in df_cleaned.columns:
        ticket_type_counts = df_cleaned['Ticket Type'].value_counts()
        fig_pie, ax_pie = plt.subplots(figsize=(6, 6))
        ax_pie.pie(ticket_type_counts, labels=ticket_type_counts.index, autopct='%1.1f%%', startangle=140,
                   colors=sns.color_palette('pastel', len(ticket_type_counts)))
        ax_pie.set_title('Ticket Type Distribution', fontsize=14, fontweight='bold')
        st.pyplot(fig_pie)


col3, col4 = st.columns(2)


with col3:
    st.subheader("📊 Ticket Status Distribution (Pie Chart)")
    if 'Ticket Status' in df_cleaned.columns:
        ticket_status_counts = df_cleaned['Ticket Status'].value_counts()
        fig_status_pie, ax_status_pie = plt.subplots(figsize=(6, 6))
        ax_status_pie.pie(ticket_status_counts, labels=ticket_status_counts.index, autopct='%1.1f%%', startangle=140,
                          colors=sns.color_palette('pastel', len(ticket_status_counts)))
        ax_status_pie.set_title('Ticket Status Distribution', fontsize=14, fontweight='bold')
        st.pyplot(fig_status_pie)


with col4:
    st.subheader("📊 Tickets Over Time (Line Chart)")
    if 'Date of Purchase' in df_cleaned.columns:
        tickets_over_time = df_cleaned['Date of Purchase'].value_counts().sort_index()
        fig_line, ax_line = plt.subplots(figsize=(10, 6))
        tickets_over_time.plot(kind='line', marker='o', color='blue', linestyle='-', ax=ax_line)
        ax_line.set_title('Tickets Received Over Time', fontsize=14, fontweight='bold')
        ax_line.set_xlabel('Date of Purchase', fontsize=12)
        ax_line.set_ylabel('Number of Tickets', fontsize=12)
        ax_line.grid(visible=True, which='both', linestyle='--', linewidth=0.5)
        st.pyplot(fig_line)
