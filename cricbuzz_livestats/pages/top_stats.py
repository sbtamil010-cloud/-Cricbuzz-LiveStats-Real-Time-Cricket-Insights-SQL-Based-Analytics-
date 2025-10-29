def show_top_queries():
    print("🏠 SQL QUERIES")
# cricbuzz_style_app.py
import sqlite3
import streamlit as st
import pandas as pd

DB_NAME = "players.db"

# ------------------ DB (schema + sample) ------------------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS players (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        country TEXT,
        role TEXT,
        batting_style TEXT,
        bowling_style TEXT,
        birth_date TEXT,
        birth_place TEXT,
        nickname TEXT,
        height TEXT,
        matches_test INT,
        runs_test INT,
        matches_odi INT,
        runs_odi INT,
        matches_t20 INT,
        runs_t20 INT,
        matches_ipl INT,
        runs_ipl INT,
        profile TEXT
    )
    """)
    conn.commit()
    conn.close()

def insert_sample_players():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    players = [
        ("MS Dhoni", "India", "WK-Batsman", "Right Handed Bat", "Right-arm medium",
         "07 Jul 1981", "Ranchi, Bihar (now Jharkhand)", "Mahi", "5 ft 11 in",
         90, 4876, 350, 10773, 98, 1617, 278, 5439,
         "Dhoni’s journey from a ticket collector in Ranchi to becoming India’s most successful captain is legendary. "
         "He led India to the 2007 T20 World Cup, 2011 ODI World Cup, and 2013 Champions Trophy. Known as ‘Captain Cool’, "
         "Dhoni is celebrated for his calmness, finishing ability, and sharp wicketkeeping skills. His helicopter shot remains iconic."),

        ("Virat Kohli", "India", "Batsman", "Right Handed Bat", "None",
         "05 Nov 1988", "Delhi", "King Kohli", "5 ft 9 in",
         111, 8848, 292, 13626, 117, 4008, 237, 7263,
         "Modern batting great, known as the chase master."),

        ("Rohit Sharma", "India", "Batsman", "Right Handed Bat", "Off spin",
         "30 Apr 1987", "Nagpur, Maharashtra", "Hitman", "5 ft 8 in",
         55, 4137, 262, 10709, 151, 3853, 243, 6211,
         "Known for big hundreds and captain of India in all formats.")
    ]
    for p in players:
        cur.execute("SELECT COUNT(*) FROM players WHERE name=?", (p[0],))
        if cur.fetchone()[0] == 0:
            cur.execute("""
            INSERT INTO players (
                name, country, role, batting_style, bowling_style,
                birth_date, birth_place, nickname, height,
                matches_test, runs_test, matches_odi, runs_odi,
                matches_t20, runs_t20, matches_ipl, runs_ipl, profile
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, p)
    conn.commit()
    conn.close()

# ------------------ DB access ------------------
def search_players(keyword):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT id, name, country, role, batting_style FROM players WHERE name LIKE ? OR country LIKE ?", (f"%{keyword}%", f"%{keyword}%"))
    r = cur.fetchall()
    conn.close()
    return r

def get_player_details(pid):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT * FROM players WHERE id=?", (pid,))
    r = cur.fetchone()
    conn.close()
    return r

# ------------------ Tables builders ------------------
def build_batting_table(player_row):
    formats = ["Test", "ODI", "T20", "IPL"]
    matches = []
    runs = []
    avg = []
    sr = []
    for (m_idx, r_idx) in [(10,11),(12,13),(14,15),(16,17)]:
        m = player_row[m_idx] if player_row and len(player_row) > m_idx and player_row[m_idx] is not None else "—"
        rn = player_row[r_idx] if player_row and len(player_row) > r_idx and player_row[r_idx] is not None else "—"
        matches.append(m)
        runs.append(rn)
        avg.append("—")   # placeholder (extend schema to compute)
        sr.append("—")
    df = pd.DataFrame({
        "Format": formats,
        "Matches": matches,
        "Runs": runs,
        "Average": avg,
        "SR": sr
    })
    return df

def build_bowling_table(player_row):
    formats = ["Test", "ODI", "T20", "IPL"]
    matches = []
    wickets = []
    econ = []
    for (m_idx,) in [(10,),(12,),(14,),(16,)]:
        m = player_row[m_idx] if player_row and len(player_row) > m_idx and player_row[m_idx] is not None else "—"
        matches.append(m)
        wickets.append("—")
        econ.append("—")
    df = pd.DataFrame({
        "Format": formats,
        "Matches": matches,
        "Wickets": wickets,
        "Econ": econ
    })
    return df

# ------------------ Cricbuzz-like CSS ------------------
CRICBUZZ_CSS = """
<style>
/* page background + font */
html, body, [class*="css"]  {
    font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
    background: #0f1720;
    color: #e6eef3;
}

/* top header */
.cric-header {
    background: linear-gradient(90deg,#0b2a1b,#04331f);
    padding: 14px 18px;
    border-bottom: 3px solid #134e2b;
    margin-bottom: 18px;
    border-radius: 6px;
}
.cric-title {
    font-size: 26px;
    font-weight: 700;
    color: #fff;
    display: inline-block;
    vertical-align: middle;
}
.cric-sub {
    color: #bfe5c7;
    font-size: 13px;
    margin-left: 10px;
}

/* search box */
.stTextInput > div > input {
    background: #071016;
    border: 1px solid #134e2b;
    color: #dff8e6;
    padding: 10px;
    border-radius: 6px;
}

/* player card list */
.player-card {
    background: linear-gradient(180deg,#071a10,#052116);
    border: 1px solid rgba(30,120,60,0.25);
    padding: 12px;
    margin-bottom: 10px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    gap: 12px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.6);
}
.player-avatar {
    width:64px;
    height:64px;
    border-radius: 6px;
    background: linear-gradient(90deg,#1b5e20,#66bb6a);
    display:flex;
    align-items:center;
    justify-content:center;
    font-weight:700;
    color:#052116;
    font-size:18px;
}
.player-meta { flex: 1; }
.player-name { font-weight:700; font-size:16px; color:#eafaf1; }
.player-sub { color:#bfe5c7; font-size:12px; margin-top:2px; }

/* action button */
.cric-btn {
    background: #1b5e20;
    color: #fff;
    padding: 6px 10px;
    border-radius: 6px;
    border: none;
    font-weight:600;
    cursor:pointer;
}
.cric-btn:hover { opacity:0.9; }

/* profile area */
.profile-card {
    background: linear-gradient(180deg,#051514,#062217);
    border: 1px solid #113a26;
    padding: 14px;
    border-radius: 8px;
    margin-top: 12px;
}

/* green-styled table */
.green-table table {
    border-collapse: collapse;
    width: 100%;
    border: 1px solid rgba(30,120,60,0.3);
    font-size:14px;
}
.green-table th {
    background-color: #1b5e20;
    color: white;
    padding: 8px;
    text-align: center;
    font-weight: 700;
}
.green-table td {
    border: 1px solid rgba(30,120,60,0.15);
    padding: 8px;
    text-align: center;
    color: #c8f3d0;
    background-color: rgba(24,80,35,0.05);
}

/* small responsive tweaks */
@media (max-width: 600px) {
    .player-card { flex-direction: column; align-items: flex-start; }
    .player-avatar { width:56px; height:56px; }
}
</style>
"""

# ------------------ STREAMLIT UI ------------------
def main():
    st.set_page_config(page_title="Cricbuzz-Style Player Search", layout="wide")
    st.markdown(CRICBUZZ_CSS, unsafe_allow_html=True)

    # header
    st.markdown("""
    <div class="cric-header">
        <span class="cric-title">CricBuzz — Player Search (Demo)</span>
        <span class="cric-sub">Search players · profiles · batting & bowling summaries</span>
    </div>
    """, unsafe_allow_html=True)

    # initialize DB and sample data
    init_db()
    insert_sample_players()

    # Search area
    c1, c2 = st.columns([3,1])
    with c1:
        keyword = st.text_input("", placeholder="Search for players, e.g. 'Dhoni' or 'India'...")
    with c2:
        st.write("")  # spacer
        st.markdown('<button class="cric-btn" onclick="document.querySelector(\'input[type=text]\').focus()">🔍 Search</button>', unsafe_allow_html=True)

    if not keyword:
        st.info("Type a player name or country to search. Try: Dhoni, Kohli, Rohit")
        return

    results = search_players(keyword)
    if not results:
        st.warning("No players found. Try a different keyword.")
        return

    # left column: results list, right column: profile
    left, right = st.columns([1,2])
    selected_player_id = None

    with left:
        st.markdown("#### Results")
        for pid, name, country, role, bat_style in results:
            # create a small HTML player card and button
            card_html = f"""
            <div class="player-card">
                <div class="player-avatar">{name.split()[0][0:2].upper()}</div>
                <div class="player-meta">
                    <div class="player-name">{name}</div>
                    <div class="player-sub">{role} · {country} · {bat_style}</div>
                </div>
                <form action="?">
                    <input type="hidden" name="select" value="{pid}">
                    <button class="cric-btn" onclick="window.location.href=window.location.pathname+'?select={pid}'; return false;">View</button>
                </form>
            </div>
            """
            st.markdown(card_html, unsafe_allow_html=True)

        # read query string param (simple way to capture "View" clicks)
        query_params = st.experimental_get_query_params()
        if "select" in query_params:
            try:
                selected_player_id = int(query_params["select"][0])
            except:
                selected_player_id = None

    with right:
        if selected_player_id is None:
            st.markdown("<div class='profile-card'><b>Select a player</b> from the left to view the full profile and stats.</div>", unsafe_allow_html=True)
            return

        player = get_player_details(selected_player_id)
        if not player:
            st.error("Player not found.")
            return

        # Header row: name + quick meta
        st.markdown(f"<div class='profile-card'><h2 style='margin:4px 0 6px 0'>{player[1]}</h2>"
                    f"<div style='color:#bfe5c7'>{player[2]} · {player[3]} · {player[4]}</div></div>", unsafe_allow_html=True)

        # Two-column profile summary
        p1, p2 = st.columns([2,3])
        with p1:
            st.markdown(f"**Born:** {player[6]}  \n**Place:** {player[7]}  \n**Nickname:** {player[8]}  \n**Height:** {player[9]}")
        with p2:
            st.markdown("### Career Overview")
            st.markdown(f"- Tests: {player[10]} matches, {player[11]} runs")
            st.markdown(f"- ODIs: {player[12]} matches, {player[13]} runs")
            st.markdown(f"- T20s: {player[14]} matches, {player[15]} runs")
            st.markdown(f"- IPL: {player[16]} matches, {player[17]} runs")

        st.write("---")
        # Batting and bowling tables (styled green)
        batting_df = build_batting_table(player)
        bowling_df = build_bowling_table(player)

        st.markdown("<div style='display:flex; gap:18px;'>", unsafe_allow_html=True)
        st.markdown(f"<div style='flex:1'><h4 style='margin-bottom:6px'>🏏 Batting Career Summary</h4>"
                    + batting_df.to_html(classes="green-table", index=False) + "</div>", unsafe_allow_html=True)
        st.markdown(f"<div style='flex:1'><h4 style='margin-bottom:6px'>🎯 Bowling Career Summary</h4>"
                    + bowling_df.to_html(classes="green-table", index=False) + "</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.write("---")
        st.subheader("📝 Full Profile")
        st.write(player[18] or "—")

if __name__ == "__main__":
    main()