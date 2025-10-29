def show_crud_operations():
    print("🏠 SQL QUERIES") 
    # crud_operations.py

import streamlit as st
import sqlite3

# -------------------------
# Database Functions
# -------------------------

def create_table():
    conn = sqlite3.connect("cricket.db")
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
    conn.close()

def add_player(name, team, matches, runs, wickets):
    conn = sqlite3.connect("cricket.db")
    c = conn.cursor()
    c.execute("INSERT INTO players (name, team, matches, runs, wickets) VALUES (?, ?, ?, ?, ?)",
              (name, team, matches, runs, wickets))
    conn.commit()
    conn.close()

def view_players():
    conn = sqlite3.connect("cricket.db")
    c = conn.cursor()
    c.execute("SELECT * FROM players")
    data = c.fetchall()
    conn.close()
    return data

def update_player(player_id, name, team, matches, runs, wickets):
    conn = sqlite3.connect("cricket.db")
    c = conn.cursor()
    c.execute("""
        UPDATE players 
        SET name=?, team=?, matches=?, runs=?, wickets=?
        WHERE id=?
    """, (name, team, matches, runs, wickets, player_id))
    conn.commit()
    conn.close()

def delete_player(player_id):
    conn = sqlite3.connect("cricket.db")
    c = conn.cursor()
    c.execute("DELETE FROM players WHERE id=?", (player_id,))
    conn.commit()
    conn.close()

# -------------------------
# Streamlit UI
# -------------------------

def app():
    st.title("⚡ CRUD Operations on Player Stats")

    create_table()  # Ensure table exists

    menu = ["Add Player", "View Players", "Update Player", "Delete Player"]
    choice = st.sidebar.selectbox("Select Action", menu)

    if choice == "Add Player":
        st.subheader("➕ Add New Player")
        name = st.text_input("Player Name")
        team = st.text_input("Team")
        matches = st.number_input("Matches", min_value=0, step=1)
        runs = st.number_input("Runs", min_value=0, step=1)
        wickets = st.number_input("Wickets", min_value=0, step=1)
        if st.button("Add Player"):
            add_player(name, team, matches, runs, wickets)
            st.success(f"✅ {name} added successfully!")

    elif choice == "View Players":
        st.subheader("📋 Player Stats")
        players = view_players()
        if players:
            st.table(players)
        else:
            st.info("No players found in database.")

    elif choice == "Update Player":
        st.subheader("✏️ Update Player Info")
        players = view_players()
        if players:
            player_dict = {f"{p[0]} - {p[1]}": p for p in players}
            selected_player = st.selectbox("Select Player to Update", list(player_dict.keys()))
            player = player_dict[selected_player]

            new_name = st.text_input("Name", player[1])
            new_team = st.text_input("Team", player[2])
            new_matches = st.number_input("Matches", min_value=0, value=player[3])
            new_runs = st.number_input("Runs", min_value=0, value=player[4])
            new_wickets = st.number_input("Wickets", min_value=0, value=player[5])

            if st.button("Update Player"):
                update_player(player[0], new_name, new_team, new_matches, new_runs, new_wickets)
                st.success(f"✅ {new_name} updated successfully!")
        else:
            st.info("No players available to update.")

    elif choice == "Delete Player":
        st.subheader("🗑️ Delete Player")
        players = view_players()
        if players:
            player_dict = {f"{p[0]} - {p[1]}": p for p in players}
            selected_player = st.selectbox("Select Player to Delete", list(player_dict.keys()))
            player_id = player_dict[selected_player][0]

            if st.button("Delete Player"):
                delete_player(player_id)
                st.warning(f"🗑️ Player {selected_player} deleted.")
        else:
            st.info("No players available to delete.")

# Run app standalone
if __name__ == "__main__":
    app()
 