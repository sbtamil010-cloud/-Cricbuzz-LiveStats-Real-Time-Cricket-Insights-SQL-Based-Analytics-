def show_home():
    print("🏠 Welcome to Cricbuzz Live Stats Dashboard")
# home.py

import streamlit as st

def app():
    # Page Title
    st.title("🏏 Cricbuzz LiveStats")
    st.subheader("Real-Time Cricket Insights & SQL-Based Analytics")

    # Overview Section
    st.markdown(
        """
        ### 📌 Project Overview  
        Welcome to **Cricbuzz LiveStats**, a real-time cricket analytics dashboard built using  
        **Python, SQL, Streamlit, and REST APIs**.  

        This platform integrates **live match data** with a SQL backend to deliver:  
        - ⚡ Instant score & match updates  
        - 📊 Player & team performance stats  
        - 🔎 Interactive search & filtering  
        - 🗂️ Historical analysis with SQL queries  
        """
    )

    # About Project Section
    st.markdown(
        """
        ### 🧑‍💻 About This Project  
        This project was designed to demonstrate how **data engineering + analytics + visualization**  
        can come together in a **sports domain**.  

        **Skills & Tools Gained:**  
        - Python (Data Processing & APIs)  
        - SQL (Database Management & Queries)  
        - Streamlit (Interactive Web App)  
        - JSON & REST APIs (Data Integration)  

        🎯 The ultimate goal is to provide cricket fans and analysts with **a single platform**  
        to explore **live updates, historical data, and advanced insights**.  
        """
    )

    # Footer
    st.info("🚀 Use the sidebar to navigate through different pages (Live Matches, Player Stats, Team Analytics, etc.)")

# Run app directly (useful if testing this page standalone)
if __name__ == "__main__":
    app()
