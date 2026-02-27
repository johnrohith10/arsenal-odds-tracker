import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Arsenal vs Man Utd · Odds Tracker", page_icon="⚽", layout="wide")

RAW_EVENTS = [
    (0,  "0-0", 62, 20, 18, None,         None,      "⚽ Kick-off at Emirates. Arsenal start as heavy favourites — home, top of the table."),
    (3,  "0-0", 63, 19, 18, "shot",       "arsenal", "Rice free-kick deflects off the wall — Lammens tips behind for a corner."),
    (7,  "0-0", 64, 19, 17, "shot_saved", "arsenal", "Zubimendi header tipped over by Lammens. Arsenal dominating early."),
    (11, "0-0", 63, 20, 17, "chance",     "arsenal", "Saka drives inside — Shaw deflects behind. Relentless Arsenal pressure."),
    (14, "0-0", 62, 20, 18, "counter",    "manutd",  "Mbeumo on the break! First real United counter. Move breaks down."),
    (16, "0-0", 63, 20, 17, "shot_saved", "arsenal", "Odegaard curls from 22 yards — Lammens tips around the post."),
    (20, "0-0", 62, 20, 18, "chance",     "manutd",  "Fernandes played in behind! Saliba slides in with a last-ditch block."),
    (24, "0-0", 63, 20, 17, "shot",       "arsenal", "Jesus shoots first time in the box — deflects wide off a defender."),
    (26, "0-0", 62, 20, 18, "chance",     "manutd",  "Mbeumo crosses low, Fernandes slides but miscues wide. Arsenal nervous."),
    (29, "1-0", 76, 15,  9, "goal",       "arsenal", "⚽ GOAL — L. MARTINEZ OG (29') | Odegaard's volley clips Martinez's leg and flies in! Arsenal lead! Probability spikes to 76%."),
    (32, "1-0", 74, 16, 10, "chance",     "manutd",  "Fernandes lurks behind Saliba — Saliba recovers to poke clear."),
    (34, "1-0", 73, 16, 11, "chance",     "manutd",  "Mbeumo drives at Raya — keeper rushes out and smothers. United growing."),
    (37, "1-1", 57, 25, 18, "goal",       "manutd",  "⚽ GOAL — B. MBEUMO (37') | Zubimendi horror backpass — Mbeumo intercepts, rounds Raya, taps in. His 50th PL goal! Odds collapse."),
    (40, "1-1", 56, 25, 19, "shot",       "manutd",  "Mbeumo tries an audacious lob-volley from 20 yards — drifts wide."),
    (43, "1-1", 57, 25, 18, "shot",       "arsenal", "Saka curls toward the far post — wide. Both teams going for it."),
    (45, "1-1", 55, 26, 19, "ht",         None,      "🔔 HALF TIME — Arsenal 1-1 Man Utd. Arsenal dominated but punished by Zubimendi error."),
    (48, "1-1", 54, 26, 20, "shot_saved", "arsenal", "Jesus shoots low — Lammens saves. Arsenal back on the front foot."),
    (50, "1-2", 34, 21, 45, "goal",       "manutd",  "⚽ GOAL — P. DORGU (50') | One-two with Fernandes, hammers half-volley off the bar! United lead — SHOCK!"),
    (51, "1-2", 33, 21, 46, "var",        None,      "🔍 VAR CHECK — Possible handball by Dorgu. Evidence inconclusive — GOAL STANDS."),
    (55, "1-2", 35, 22, 43, "post",       "arsenal", "😱 POST! Saka clips the outside of the post! Lammens beaten. So close."),
    (58, "1-2", 38, 21, 41, "sub4",       "arsenal", "🔄 QUADRUPLE SUB — White, Merino, Eze, Gyokeres all come on. Arteta all-in."),
    (62, "1-2", 38, 21, 41, "shot_saved", "arsenal", "Merino header from corner — Lammens tips over. Arsenal building."),
    (65, "1-2", 37, 21, 42, "penalty",    "arsenal", "🚫 PENALTY APPEAL — Merino shot hits Maguire arm! Pawson unmoved. VAR agrees."),
    (67, "1-2", 35, 21, 44, "yellow",     "arsenal", "🟨 YELLOW — Rice booked for professional foul on Mainoo."),
    (69, "1-2", 36, 21, 43, "sub",        "manutd",  "🔄 SUB — Cunha comes on for Mbeumo. United managing the game."),
    (72, "1-2", 37, 21, 42, "shot",       "arsenal", "Gyokeres turns and shoots — off target. Still searching for equaliser."),
    (75, "1-2", 39, 21, 40, "sub",        "arsenal", "🔄 SUB — Madueke on for Trossard. 15 minutes left."),
    (76, "1-2", 40, 22, 38, "shot_saved", "arsenal", "SAKA DRIVES LOW — Lammens key save diving left! Corner. Pressure mounting."),
    (79, "1-2", 39, 21, 40, "yellow",     "arsenal", "🟨 YELLOW — Eze booked for dissent. Arsenal frustration boiling over."),
    (81, "1-2", 41, 22, 37, "sub",        "manutd",  "🔄 SUB — Sesko on for Dorgu. United trying to see it out. 9 mins left."),
    (83, "1-2", 43, 22, 35, "shot_saved", "arsenal", "Saka forces another Lammens save — corner. Equaliser feels imminent..."),
    (84, "2-2", 52, 32, 16, "goal",       "arsenal", "⚽ GOAL — M. MERINO (84') | Saka corner — Merino pokes home! 2-2! Emirates ERUPTS!"),
    (86, "2-2", 49, 33, 18, None,         None,      "Arsenal on top now — could they win this? United scrambling. 4 added minutes..."),
    (87, "2-3", 13, 11, 76, "goal",       "manutd",  "⚽ GOAL — M. CUNHA (87') | Cunha turns and CURLS A STUNNING 25-YARD DRIVE into the corner. SUCKER PUNCH. 2-3!"),
    (88, "2-3", 11, 10, 79, "sub",        "manutd",  "🔄 SUB — Mazraoui on for Amad. United running down the clock."),
    (90, "2-3",  8,  7, 85, "shot_saved", "arsenal", "Gyokeres heads powerfully — Lammens FINGERTIP SAVE! United holding on!"),
    (92, "2-3",  0,  0,100, "ft",         None,      "🏁 FULL TIME — Arsenal 2-3 Man Utd. Sensational comeback. Carrick's United stun the Emirates!"),
]

def build_timeline():
    rows = []
    for minute in range(93):
        before = next((e for e in reversed(RAW_EVENTS) if e[0] <= minute), RAW_EVENTS[0])
        after  = next((e for e in RAW_EVENTS if e[0] >= minute), RAW_EVENTS[-1])
        if before[0] == after[0] or before[0] == minute:
            rows.append({"minute": minute, "score": before[1], "arsenal": before[2], "draw": before[3], "utd": before[4], "event": before[5], "team": before[6], "text": before[7]})
        else:
            t = (minute - before[0]) / (after[0] - before[0])
            rows.append({"minute": minute, "score": before[1], "arsenal": round(before[2]+(after[2]-before[2])*t), "draw": round(before[3]+(after[3]-before[3])*t), "utd": round(before[4]+(after[4]-before[4])*t), "event": None, "team": None, "text": before[7]})
    for row in rows:
        m = row["minute"]
        b = next((e for e in reversed(RAW_EVENTS) if e[0] <= m), RAW_EVENTS[0])
        row["score"] = b[1]
    return rows

def to_odds(p):
    return f"{100/p:.2f}" if p > 0 else "—"

TL = build_timeline()
df = pd.DataFrame(TL)

st.markdown("""
<div style='text-align:center;font-size:12px;color:#888;letter-spacing:0.15em;margin-bottom:4px'>
PREMIER LEAGUE · MATCHWEEK 24 · 25 JAN 2026 · EMIRATES STADIUM
</div>
<div style='text-align:center;font-size:38px;font-weight:800;margin-bottom:16px'>
<span style='color:#ef4444'>ARSENAL</span> &nbsp;2 – 3&nbsp; <span style='color:#f59e0b'>MAN UTD</span>
</div>
""", unsafe_allow_html=True)

minute = st.slider("⏱ Drag to scrub through the match minute by minute", 0, 92, 0, format="%d'")

st.markdown("**⚽ Jump to a goal:**")
c1,c2,c3,c4,c5 = st.columns(5)
for col, gm, label in [(c1,29,"OG 29'"),(c2,37,"Mbeumo 37'"),(c3,50,"Dorgu 50'"),(c4,84,"Merino 84'"),(c5,87,"Cunha 87'")]:
    with col:
        if st.button(f"⚽ {label}"):
            minute = gm

st.divider()

cur = df[df["minute"] <= minute].iloc[-1]
ars, drw, utd = int(cur["arsenal"]), int(cur["draw"]), int(cur["utd"])
period = "HT" if minute==45 else ("FT" if minute>=92 else f"{minute}'")

m1,m2,m3,m4,m5 = st.columns(5)
with m1:
    st.metric("🔴 Arsenal Win", to_odds(ars), f"{ars}% probability")
with m2:
    st.metric("⚪ Draw", to_odds(drw), f"{drw}%")
with m3:
    st.metric("⏱ Score / Time", cur["score"], period)
with m4:
    st.metric("🟡 Man Utd Win", to_odds(utd), f"{utd}%")
with m5:
    best_team = max([("ARS",ars),("DRW",drw),("UTD",utd)], key=lambda x: x[1])
    p = best_team[1]
    edge = round((p/100)*(100/p*0.94)-1, 2) if p > 0 else -1
    st.metric("💰 Value Bet", best_team[0], f"edge: {edge:+.2f}")

st.divider()

col1, col2 = st.columns([3,2])

with col1:
    st.markdown("#### 📈 Win Probability Timeline")
    chart = df[df["minute"] <= max(minute,1)]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=chart["minute"], y=chart["arsenal"], fill="tozeroy", name="Arsenal", line=dict(color="#ef4444", width=2), fillcolor="rgba(239,68,68,0.15)"))
    fig.add_trace(go.Scatter(x=chart["minute"], y=chart["draw"],    fill="tozeroy", name="Draw",    line=dict(color="#94a3b8", width=1.5), fillcolor="rgba(148,163,184,0.08)"))
    fig.add_trace(go.Scatter(x=chart["minute"], y=chart["utd"],     fill="tozeroy", name="Man Utd", line=dict(color="#f59e0b", width=2), fillcolor="rgba(245,158,11,0.15)"))
    for gm, gl in [(29,"OG"),(37,"Mbeumo"),(50,"Dorgu"),(84,"Merino"),(87,"Cunha")]:
        if gm <= minute:
            fig.add_vline(x=gm, line_dash="dot", line_color="#22c55e", line_width=1.5, annotation_text=gl, annotation_font_size=9, annotation_font_color="#22c55e")
    if minute >= 45:
        fig.add_vline(x=45, line_dash="dash", line_color="#555", line_width=1)
    fig.add_vline(x=minute, line_color="#ef4444", line_width=2)
    fig.update_layout(
        paper_bgcolor="#0d111d", plot_bgcolor="#0d111d",
        font=dict(color="#94a3b8", size=10),
        xaxis=dict(range=[0,92], gridcolor="#1e293b", tickvals=[0,10,20,30,45,50,60,70,80,90], ticktext=["0'","10'","20'","30'","HT","50'","60'","70'","80'","90'"]),
        yaxis=dict(range=[0,100], gridcolor="#1e293b", ticksuffix="%"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, bgcolor="rgba(0,0,0,0)"),
        margin=dict(l=40,r=20,t=40,b=30), height=320, hovermode="x unified"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("#### 📋 Commentary")
    key_evts = df[(df["minute"]<=minute) & (df["event"].notna())]
    if len(key_evts) > 0:
        last = key_evts.iloc[-1]
        border = "#22c55e" if last["event"]=="goal" else "#ef4444"
        st.markdown(f"""<div style='border-left:3px solid {border};padding:12px 16px;background:#111827;border-radius:0 8px 8px 0;font-size:13px;line-height:1.7;color:#cbd5e1;margin-bottom:12px'>{last['text']}</div>""", unsafe_allow_html=True)

    st.markdown("**Recent events:**")
    recent = df[(df["minute"]<=minute) & (df["event"].notna())].tail(5).iloc[::-1]
    icons = {"goal":"⚽","shot_saved":"🧤","sub":"🔄","sub4":"🔄🔄","yellow":"🟨","var":"🔍","ht":"🔔","ft":"🏁","penalty":"🚫","post":"🎯","counter":"⚡","shot":"💨","chance":"⚡"}
    for _, row in recent.iterrows():
        icon = icons.get(str(row["event"]),"·")
        team = "ARS" if row["team"]=="arsenal" else "MUN" if row["team"]=="manutd" else "—"
        st.markdown(f"""<div style='border-left:2px solid #333;padding:6px 10px;margin-bottom:4px;font-size:11px;color:#94a3b8'><b style='color:#64748b'>{icon} {int(row['minute'])}' · {team}</b><br>{str(row['text'])[:90]}...</div>""", unsafe_allow_html=True)

st.divider()
st.markdown("<div style='text-align:center;font-size:11px;color:#475569'>Model: Dixon-Coles Poisson · In-play: score + time decay · For educational purposes only</div>", unsafe_allow_html=True)
