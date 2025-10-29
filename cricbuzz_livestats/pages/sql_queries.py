import streamlit as st
import pandas as pd
import sqlalchemy

# -----------------------------
# Database connection setup
# -----------------------------
DB_URI = "sqlite:///cricket.db"
engine = sqlalchemy.create_engine(DB_URI)

# -----------------------------
# Helper function
# -----------------------------
def run_query(query):
    try:
        df = pd.read_sql(query, engine)
        return df
    except Exception as e:
        st.error(f"Error: {e}")
        return pd.DataFrame()

# -----------------------------
# Sidebar Menu
# -----------------------------
menu = [
    "Q1: Indian Players",
    "Q2: Matches in Last 30 Days",
    "Q3: Top 10 ODI Run Scorers",
    "Q4: Venues with >50k Capacity",
    "Q5: Matches Won by Teams",
    "Q6: Count Players by Role",
    "Q7: Highest Scores by Format",
    "Q8: Series Started in 2024",
    "Q9: All-rounders (1000+ runs & 50+ wickets)",
    "Q10: Last 20 Completed Matches",
    "Q11: Player Performance Across Formats",
    "Q12: Team Home vs Away Performance",
    "Q13: 100+ Partnerships",
    "Q14: Bowling Performance at Venues",
    "Q15: Player Performance in Close Matches",
    "Q16: Yearly Batting Performance",
    "Q17: Toss Advantage Analysis",
    "Q18: Most Economical Bowlers",
    "Q19: Consistent Batsmen",
    "Q20: Matches & Averages by Format",
    "Q21: Player Ranking System",
    "Q22: Head-to-Head Analysis",
    "Q23: Recent Player Form",
    "Q24: Successful Partnerships",
    "Q25: Career Trajectory (Time Series)",
]

choice = st.sidebar.radio("Select a Question", menu)

# -----------------------------
# Queries for each Question
# -----------------------------

if choice == "Q1: Indian Players":
    q = """
    SELECT full_name, playing_role, batting_style, bowling_style
    FROM players
    WHERE country = 'India';
    """
    st.dataframe(run_query(q))

elif choice == "Q2: Matches in Last 30 Days":
    q = """
    SELECT match_description, team1, team2, venue_name, city, match_date
    FROM matches m
    JOIN venues v ON m.venue_id = v.venue_id
    WHERE match_date >= DATE('now', '-30 day')
    ORDER BY match_date DESC;
    """
    st.dataframe(run_query(q))

elif choice == "Q3: Top 10 ODI Run Scorers":
    q = """
    SELECT p.full_name, SUM(b.runs) as total_runs,
           ROUND(AVG(b.batting_average),2) as avg,
           SUM(b.centuries) as centuries
    FROM batting_stats b
    JOIN players p ON p.player_id=b.player_id
    WHERE format='ODI'
    GROUP BY p.full_name
    ORDER BY total_runs DESC
    LIMIT 10;
    """
    st.dataframe(run_query(q))

elif choice == "Q4: Venues with >50k Capacity":
    q = """
    SELECT venue_name, city, country, capacity
    FROM venues
    WHERE capacity > 50000
    ORDER BY capacity DESC;
    """
    st.dataframe(run_query(q))

elif choice == "Q5: Matches Won by Teams":
    q = """
    SELECT winning_team, COUNT(*) as total_wins
    FROM matches
    WHERE status='completed'
    GROUP BY winning_team
    ORDER BY total_wins DESC;
    """
    st.dataframe(run_query(q))

elif choice == "Q6: Count Players by Role":
    q = "SELECT playing_role, COUNT(*) as total_players FROM players GROUP BY playing_role;"
    st.dataframe(run_query(q))

elif choice == "Q7: Highest Scores by Format":
    q = """
    SELECT format, p.full_name, MAX(runs) as highest_score
    FROM batting_stats b
    JOIN players p ON b.player_id=p.player_id
    GROUP BY format;
    """
    st.dataframe(run_query(q))

elif choice == "Q8: Series Started in 2024":
    q = "SELECT series_name, host_country, match_type, start_date FROM series WHERE start_date LIKE '2024%';"
    st.dataframe(run_query(q))

elif choice == "Q9: All-rounders (1000+ runs & 50+ wickets)":
    q = """
    SELECT p.full_name,
           SUM(b.runs) as total_runs,
           SUM(w.wickets) as total_wickets
    FROM players p
    LEFT JOIN batting_stats b ON p.player_id=b.player_id
    LEFT JOIN bowling_stats w ON p.player_id=w.player_id
    GROUP BY p.full_name
    HAVING total_runs>=1000 AND total_wickets>=50;
    """
    st.dataframe(run_query(q))

elif choice == "Q10: Last 20 Completed Matches":
    q = "SELECT match_description, team1, team2, match_date, winning_team FROM matches WHERE status='completed' ORDER BY match_date DESC LIMIT 20;"
    st.dataframe(run_query(q))

elif choice == "Q11: Player Performance Across Formats":
    q = """
    SELECT p.full_name, format,
           SUM(runs) as total_runs,
           SUM(wickets) as total_wickets
    FROM players p
    LEFT JOIN batting_stats b ON p.player_id=b.player_id
    LEFT JOIN bowling_stats w ON p.player_id=w.player_id AND b.match_id=w.match_id
    GROUP BY p.full_name, format;
    """
    st.dataframe(run_query(q))

elif choice == "Q12: Team Home vs Away Performance":
    q = "SELECT team, home_or_away, COUNT(*) as matches, SUM(CASE WHEN result='Win' THEN 1 ELSE 0 END) as wins FROM team_performance GROUP BY team, home_or_away;"
    st.dataframe(run_query(q))

elif choice == "Q13: 100+ Partnerships":
    q = "SELECT player1, player2, partnership_runs FROM partnerships WHERE partnership_runs>=100 ORDER BY partnership_runs DESC;"
    st.dataframe(run_query(q))

elif choice == "Q14: Bowling Performance at Venues":
    q = """
    SELECT v.venue_name, p.full_name, SUM(wickets) as total_wickets
    FROM bowling_stats b
    JOIN matches m ON b.match_id=m.match_id
    JOIN venues v ON m.venue_id=v.venue_id
    JOIN players p ON p.player_id=b.player_id
    GROUP BY v.venue_name, p.full_name
    ORDER BY total_wickets DESC;
    """
    st.dataframe(run_query(q))

elif choice == "Q15: Player Performance in Close Matches":
    q = """
    SELECT p.full_name, m.match_description, b.runs, w.wickets
    FROM matches m
    LEFT JOIN batting_stats b ON m.match_id=b.match_id
    LEFT JOIN bowling_stats w ON m.match_id=w.match_id AND b.player_id=w.player_id
    JOIN players p ON p.player_id=b.player_id
    WHERE victory_margin <= 10;
    """
    st.dataframe(run_query(q))

elif choice == "Q16: Yearly Batting Performance":
    q = """
    SELECT strftime('%Y', m.match_date) as year,
           p.full_name,
           SUM(b.runs) as total_runs
    FROM batting_stats b
    JOIN matches m ON b.match_id=m.match_id
    JOIN players p ON b.player_id=p.player_id
    GROUP BY year, p.full_name
    ORDER BY year DESC;
    """
    st.dataframe(run_query(q))

elif choice == "Q17: Toss Advantage Analysis":
    q = "SELECT toss_decision, COUNT(*) as matches, SUM(CASE WHEN toss_winner=winning_team THEN 1 ELSE 0 END) as toss_win_and_match_win FROM matches GROUP BY toss_decision;"
    st.dataframe(run_query(q))

elif choice == "Q18: Most Economical Bowlers":
    q = "SELECT p.full_name, ROUND(AVG(economy_rate),2) as avg_economy FROM bowling_stats b JOIN players p ON p.player_id=b.player_id GROUP BY p.full_name ORDER BY avg_economy ASC LIMIT 10;"
    st.dataframe(run_query(q))

elif choice == "Q19: Consistent Batsmen":
    q = """
    SELECT p.full_name,
           COUNT(*) as innings,
           SUM(CASE WHEN runs>=50 THEN 1 ELSE 0 END) as fifties_plus
    FROM batting_stats b
    JOIN players p ON p.player_id=b.player_id
    GROUP BY p.full_name
    HAVING innings>=5
    ORDER BY fifties_plus DESC;
    """
    st.dataframe(run_query(q))

elif choice == "Q20: Matches & Averages by Format":
    q = "SELECT format, COUNT(DISTINCT match_id) as matches, ROUND(AVG(batting_average),2) as avg_bat FROM batting_stats GROUP BY format;"
    st.dataframe(run_query(q))

elif choice == "Q21: Player Ranking System":
    q = """
    SELECT p.full_name,
           SUM(b.runs)/100 + SUM(w.wickets)*10 as ranking_points
    FROM players p
    LEFT JOIN batting_stats b ON p.player_id=b.player_id
    LEFT JOIN bowling_stats w ON p.player_id=w.player_id
    GROUP BY p.full_name
    ORDER BY ranking_points DESC;
    """
    st.dataframe(run_query(q))

elif choice == "Q22: Head-to-Head Analysis":
    q = "SELECT team1, team2, COUNT(*) as matches, SUM(CASE WHEN winning_team=team1 THEN 1 ELSE 0 END) as team1_wins, SUM(CASE WHEN winning_team=team2 THEN 1 ELSE 0 END) as team2_wins FROM matches GROUP BY team1, team2;"
    st.dataframe(run_query(q))

elif choice == "Q23: Recent Player Form":
    q = """
    SELECT p.full_name, m.match_date, b.runs
    FROM batting_stats b
    JOIN players p ON b.player_id=p.player_id
    JOIN matches m ON m.match_id=b.match_id
    WHERE m.match_date >= DATE('now', '-90 day')
    ORDER BY m.match_date DESC;
    """
    st.dataframe(run_query(q))

elif choice == "Q24: Successful Partnerships":
    q = "SELECT player1, player2, AVG(partnership_runs) as avg_runs FROM partnerships GROUP BY player1, player2 HAVING COUNT(*)>=2 ORDER BY avg_runs DESC;"
    st.dataframe(run_query(q))

elif choice == "Q25: Career Trajectory (Time Series)":
    q = """
    SELECT p.full_name, strftime('%Y-%m', m.match_date) as month,
           SUM(b.runs) as total_runs
    FROM batting_stats b
    JOIN players p ON b.player_id=p.player_id
    JOIN matches m ON m.match_id=b.match_id
    GROUP BY p.full_name, month
    ORDER BY month;
    """
    st.dataframe(run_query(q))

st.success("✅ All 25 questions implemented with SQL queries!")
