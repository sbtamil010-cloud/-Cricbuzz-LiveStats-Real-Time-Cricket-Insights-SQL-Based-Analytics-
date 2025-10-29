# app.py
import streamlit as st
from pages import home, live_matches, top_stats, crud_operations

import streamlit as st
import sqlite3
import random
import time

# --------------------------
# Database Setup (SQLite)
# --------------------------
conn = sqlite3.connect("players.db")
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS players (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    team TEXT,
    matches INTEGER,
    runs INTEGER,
    wickets INTEGER
)
""")
conn.commit()

# --------------------------
# Dummy Live Match Generator
# --------------------------
def get_dummy_match():
    teams = [("India", "Australia"), ("England", "Pakistan"), ("CSK", "MI")]
    team1, team2 = random.choice(teams)

    # Random scores
    score1 = f"{random.randint(100,250)}/{random.randint(0,9)}"
    overs1 = round(random.uniform(10, 50), 1)
    score2 = f"{random.randint(100,250)}/{random.randint(0,9)}"
    overs2 = round(random.uniform(10, 50), 1)

    return {
        "team1": team1,
        "team2": team2,
        "status": "Live",
        "venue": random.choice(["Mumbai", "Delhi", "Chennai", "London"]),
        "team1_score": f"{score1} ({overs1} ov)",
        "team2_score": f"{score2} ({overs2} ov)"
    }

# --------------------------
# Player CRUD Operations
# --------------------------
def add_player(name, team, matches, runs, wickets):
    c.execute("INSERT INTO players (name, team, matches, runs, wickets) VALUES (?,?,?,?,?)",
              (name, team, matches, runs, wickets))
    conn.commit()

def view_players():
    c.execute("SELECT * FROM players")
    return c.fetchall()

def delete_player(player_id):
    c.execute("DELETE FROM players WHERE id=?", (player_id,))
    conn.commit()

# --------------------------
# Streamlit App
# --------------------------
st.set_page_config(page_title="🏏 Cricbuzz LiveStats (Offline)", layout="wide")
st.title("🏏 Cricbuzz LiveStats (Offline Version)")

menu = ["Live Scorecard", "Player Analytics"]
choice = st.sidebar.radio("Navigation", menu)

# --------------------------
# Live Scorecard Page
# --------------------------
if choice == "Live Scorecard":
    st.header("📡 Live Scorecard (Simulated)")

    match = get_dummy_match()

    st.subheader(f"{match['team1']} 🆚 {match['team2']}")
    st.text(f"🏟 Venue: {match['venue']}")
    st.text(f"📢 Status: {match['status']}")
    st.write(f"**{match['team1']}**: {match['team1_score']}")
    st.write(f"**{match['team2']}**: {match['team2_score']}")

    if st.button("🔄 Refresh Score"):
        st.rerun()

# --------------------------
# Player Analytics Page
# --------------------------
elif choice == "Player Analytics":
    st.header("📊 Player Analytics (CRUD)")

    with st.form("add_form"):
        name = st.text_input("Player Name")
        team = st.text_input("Team")
        matches = st.number_input("Matches", min_value=0)
        runs = st.number_input("Runs", min_value=0)
        wickets = st.number_input("Wickets", min_value=0)
        submit = st.form_submit_button("➕ Add Player")
        if submit and name:
            add_player(name, team, matches, runs, wickets)
            st.success(f"✅ Player {name} added successfully!")

    st.subheader("📋 Player Database")
    players = view_players()
    if players:
        for pid, name, team, matches, runs, wickets in players:
            st.write(f"**{name}** ({team}) - Matches: {matches}, Runs: {runs}, Wickets: {wickets}")
            if st.button(f"🗑 Delete {name}", key=pid):
                delete_player(pid)
                st.warning(f"Deleted {name}")
                st.experimental_rerun()
    else:
        st.info("No players in database yet.")


