import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

# CSS
st.markdown("""
<style>
header {visibility: hidden;}
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

.stApp {
    background-color: #0b1f3a;
    color: white;
    font-family: 'Segoe UI', sans-serif;
}

.logo {
    font-size: 36px;
    font-weight: bold;
    margin-bottom: 30px;
}

.logo span {
    color: #00c6ff;
}

div[data-testid="stTextInput"] input,
div[data-testid="stSelectbox"] > div {
    background-color: #1a2f4d !important;
    color: white !important;
    border-radius: 10px !important;
}

.result-box {
    background-color: #1a2f4d;
    padding: 15px;
    border-radius: 10px;
    margin-top: 20px;
}

.movie {
    font-size: 18px;
    margin: 6px 0;
}

div.stButton > button {
    background-color: #00c6ff;
    color: black;
    border-radius: 10px;
    padding: 10px 20px;
}
</style>
""", unsafe_allow_html=True)

# Logo
st.markdown("<div class='logo'>🎬 Cine<span>Mood</span></div>", unsafe_allow_html=True)

# Inputs
col1, col2, col3 = st.columns(3)

with col1:
    name = st.text_input("👤 Your Name")

with col2:
    moods = ['😄 Happy','🔥 Excited','❤️ Romantic','😢 Emotional','🧠 Curious','🌑 Dark']
    selected_mood = st.selectbox("🎭 Mood", moods)

with col3:
    langs = ['English','Hindi','Korean','South Indian']
    selected_lang = st.selectbox("🌍 Language", langs)

# 🔥 LARGE BALANCED DATASET
data = [

# ================= ENGLISH =================
# Happy
("Deadpool","😄 Happy","English",8.0),("The Mask","😄 Happy","English",6.9),
("Home Alone","😄 Happy","English",7.7),("Rush Hour","😄 Happy","English",7.0),
("The Hangover","😄 Happy","English",7.7),("Toy Story","😄 Happy","English",8.3),
("Mr Bean","😄 Happy","English",7.5),("Yes Man","😄 Happy","English",6.8),
("Jumanji","😄 Happy","English",6.9),("School of Rock","😄 Happy","English",7.2),

# Excited
("Avengers Endgame","🔥 Excited","English",8.4),("John Wick","🔥 Excited","English",7.9),
("Mad Max Fury Road","🔥 Excited","English",8.1),("The Dark Knight","🔥 Excited","English",9.0),
("Spider-Man NWH","🔥 Excited","English",8.2),("Gladiator","🔥 Excited","English",8.5),
("Transformers","🔥 Excited","English",7.0),("Fast & Furious","🔥 Excited","English",6.8),
("Mission Impossible","🔥 Excited","English",7.8),("Top Gun Maverick","🔥 Excited","English",8.3),

# Romantic
("Titanic","❤️ Romantic","English",7.9),("The Notebook","❤️ Romantic","English",7.8),
("La La Land","❤️ Romantic","English",8.0),("Before Sunrise","❤️ Romantic","English",8.1),
("Pride & Prejudice","❤️ Romantic","English",7.8),("Me Before You","❤️ Romantic","English",7.4),
("Notting Hill","❤️ Romantic","English",7.2),("500 Days of Summer","❤️ Romantic","English",7.7),
("Twilight","❤️ Romantic","English",5.3),("Love Actually","❤️ Romantic","English",7.6),

# Emotional
("Interstellar","😢 Emotional","English",8.6),("The Pursuit of Happyness","😢 Emotional","English",8.0),
("Forrest Gump","😢 Emotional","English",8.8),("The Green Mile","😢 Emotional","English",8.6),
("A Beautiful Mind","😢 Emotional","English",8.2),("Up","😢 Emotional","English",8.3),
("Hachi","😢 Emotional","English",8.1),("Room","😢 Emotional","English",8.1),
("The Fault in Our Stars","😢 Emotional","English",7.7),("Lion","😢 Emotional","English",8.0),

# Curious
("Inception","🧠 Curious","English",8.8),("The Matrix","🧠 Curious","English",8.7),
("Shutter Island","🧠 Curious","English",8.2),("Tenet","🧠 Curious","English",7.3),
("Memento","🧠 Curious","English",8.4),("Arrival","🧠 Curious","English",7.9),
("The Prestige","🧠 Curious","English",8.5),("Annihilation","🧠 Curious","English",6.8),
("Donnie Darko","🧠 Curious","English",8.0),("Source Code","🧠 Curious","English",7.5),

# Dark
("Joker","🌑 Dark","English",8.5),("The Conjuring","🌑 Dark","English",7.5),
("It","🌑 Dark","English",7.3),("Hereditary","🌑 Dark","English",7.3),
("The Witch","🌑 Dark","English",6.9),("Se7en","🌑 Dark","English",8.6),
("Black Swan","🌑 Dark","English",8.0),("Gone Girl","🌑 Dark","English",8.1),
("Nightcrawler","🌑 Dark","English",7.8),("Fight Club","🌑 Dark","English",8.8),

# ================= HINDI =================
# Happy
("3 Idiots","😄 Happy","Hindi",8.4),("Chhichhore","😄 Happy","Hindi",8.0),
("Hera Pheri","😄 Happy","Hindi",8.2),("Bhool Bhulaiyaa","😄 Happy","Hindi",7.3),
("Munna Bhai MBBS","😄 Happy","Hindi",8.1),("Golmaal","😄 Happy","Hindi",7.4),
("Welcome","😄 Happy","Hindi",7.0),("Housefull","😄 Happy","Hindi",5.6),
("Andaz Apna Apna","😄 Happy","Hindi",8.2),("PK","😄 Happy","Hindi",8.1),

# Excited
("Dangal","🔥 Excited","Hindi",8.4),("War","🔥 Excited","Hindi",6.5),
("Pathaan","🔥 Excited","Hindi",6.0),("Krrish","🔥 Excited","Hindi",6.4),
("Don","🔥 Excited","Hindi",7.1),("Singham","🔥 Excited","Hindi",6.8),
("Baaghi","🔥 Excited","Hindi",5.2),("Ghajini","🔥 Excited","Hindi",7.3),
("Shershaah","🔥 Excited","Hindi",8.3),("URI","🔥 Excited","Hindi",8.2),

# Romantic
("Kabir Singh","❤️ Romantic","Hindi",7.0),("DDLJ","❤️ Romantic","Hindi",8.0),
("Aashiqui 2","❤️ Romantic","Hindi",7.0),("Kal Ho Na Ho","❤️ Romantic","Hindi",8.1),
("Veer Zaara","❤️ Romantic","Hindi",7.8),("Tamasha","❤️ Romantic","Hindi",7.3),
("Rockstar","❤️ Romantic","Hindi",7.7),("Barfi","❤️ Romantic","Hindi",8.1),
("Jab We Met","❤️ Romantic","Hindi",7.9),("Love Aaj Kal","❤️ Romantic","Hindi",6.8),

# Emotional
("Taare Zameen Par","😢 Emotional","Hindi",8.3),("Anand","😢 Emotional","Hindi",8.1),
("Sanju","😢 Emotional","Hindi",7.7),("Masaan","😢 Emotional","Hindi",8.1),
("Kapoor & Sons","😢 Emotional","Hindi",7.7),("Udaan","😢 Emotional","Hindi",8.1),
("Piku","😢 Emotional","Hindi",7.6),("October","😢 Emotional","Hindi",7.5),
("Neerja","😢 Emotional","Hindi",7.6),("Kai Po Che","😢 Emotional","Hindi",7.8),

# Curious
("Andhadhun","🧠 Curious","Hindi",8.2),("Drishyam","🧠 Curious","Hindi",8.2),
("Talvar","🧠 Curious","Hindi",8.1),("Badla","🧠 Curious","Hindi",7.8),
("Kahaani","🧠 Curious","Hindi",8.1),("Special 26","🧠 Curious","Hindi",8.0),
("A Wednesday","🧠 Curious","Hindi",8.1),("Raat Akeli Hai","🧠 Curious","Hindi",7.3),
("Table No 21","🧠 Curious","Hindi",7.1),("Detective Byomkesh","🧠 Curious","Hindi",7.6),

# Dark
("Raman Raghav","🌑 Dark","Hindi",7.3),("Ugly","🌑 Dark","Hindi",8.0),
("NH10","🌑 Dark","Hindi",7.2),("Black Friday","🌑 Dark","Hindi",8.4),
("Haider","🌑 Dark","Hindi",8.1),("Raazi","🌑 Dark","Hindi",7.7),
("Ek Villain","🌑 Dark","Hindi",6.5),("Article 15","🌑 Dark","Hindi",8.1),
("Talash","🌑 Dark","Hindi",7.2),("No Smoking","🌑 Dark","Hindi",7.3),

# Happy
("Extreme Job","😄 Happy","Korean",7.8),("Midnight Runners","😄 Happy","Korean",7.3),
("Secret Zoo","😄 Happy","Korean",6.5),("Twenty","😄 Happy","Korean",6.9),
("My Annoying Brother","😄 Happy","Korean",7.4),("Luck Key","😄 Happy","Korean",7.1),
("Sunny","😄 Happy","Korean",7.8),("Miss Granny","😄 Happy","Korean",7.2),
("The Dude in Me","😄 Happy","Korean",6.8),("Hello Ghost","😄 Happy","Korean",7.5),

# Excited
("Train to Busan","🔥 Excited","Korean",7.6),("The Host","🔥 Excited","Korean",7.0),
("Along With Gods","🔥 Excited","Korean",7.2),("Veteran","🔥 Excited","Korean",7.1),
("The Outlaws","🔥 Excited","Korean",7.2),("Ashfall","🔥 Excited","Korean",6.5),
("Confidential Assignment","🔥 Excited","Korean",6.8),("The Villainess","🔥 Excited","Korean",6.7),
("Exit","🔥 Excited","Korean",7.0),("The Thieves","🔥 Excited","Korean",6.8),

# Romantic
("The Classic","❤️ Romantic","Korean",8.0),("Tune in for Love","❤️ Romantic","Korean",7.4),
("Be With You","❤️ Romantic","Korean",7.7),("My Sassy Girl","❤️ Romantic","Korean",8.0),
("Architecture 101","❤️ Romantic","Korean",7.2),("On Your Wedding Day","❤️ Romantic","Korean",7.0),
("Always","❤️ Romantic","Korean",7.7),("Love 911","❤️ Romantic","Korean",7.5),
("A Moment to Remember","❤️ Romantic","Korean",8.1),("Il Mare","❤️ Romantic","Korean",7.5),

# Emotional
("Miracle in Cell No 7","😢 Emotional","Korean",8.2),("Hope","😢 Emotional","Korean",8.3),
("Ode to My Father","😢 Emotional","Korean",7.8),("Pawn","😢 Emotional","Korean",7.6),
("A Taxi Driver","😢 Emotional","Korean",7.9),("Silenced","😢 Emotional","Korean",8.0),
("My Paparotti","😢 Emotional","Korean",7.5),("Secretly Greatly","😢 Emotional","Korean",7.0),
("More Than Blue","😢 Emotional","Korean",7.5),("Miss Baek","😢 Emotional","Korean",7.6),

# Curious
("Memories of Murder","🧠 Curious","Korean",8.1),("Burning","🧠 Curious","Korean",7.5),
("The Wailing","🧠 Curious","Korean",7.4),("Forgotten","🧠 Curious","Korean",7.4),
("The Call","🧠 Curious","Korean",7.1),("Mother","🧠 Curious","Korean",7.8),
("I Saw the Devil","🧠 Curious","Korean",7.8),("Oldboy","🧠 Curious","Korean",8.4),
("The Chaser","🧠 Curious","Korean",7.8),("Decision to Leave","🧠 Curious","Korean",7.3),

# Dark
("Parasite","🌑 Dark","Korean",8.5),("Oldboy","🌑 Dark","Korean",8.4),
("The Handmaiden","🌑 Dark","Korean",8.1),("The Witch Part 1","🌑 Dark","Korean",7.1),
("Night in Paradise","🌑 Dark","Korean",6.7),("The Drug King","🌑 Dark","Korean",6.2),
("Believer","🌑 Dark","Korean",6.7),("A Bittersweet Life","🌑 Dark","Korean",7.6),
("The Man from Nowhere","🌑 Dark","Korean",7.7),("No Mercy","🌑 Dark","Korean",7.4),

# Happy
("Doctor","😄 Happy","South Indian",7.5),("Jathi Ratnalu","😄 Happy","South Indian",7.2),
("F2","😄 Happy","South Indian",6.1),("Brochevarevarura","😄 Happy","South Indian",8.0),
("Pelli Choopulu","😄 Happy","South Indian",8.2),("Soodhu Kavvum","😄 Happy","South Indian",8.3),
("Varisu","😄 Happy","South Indian",6.0),("Ala Vaikunthapurramuloo","😄 Happy","South Indian",7.3),
("Bheeshma","😄 Happy","South Indian",6.6),("Goodachari","😄 Happy","South Indian",7.8),

# Excited
("RRR","🔥 Excited","South Indian",8.0),("Baahubali 2","🔥 Excited","South Indian",8.2),
("KGF 2","🔥 Excited","South Indian",8.3),("Pushpa","🔥 Excited","South Indian",7.6),
("Vikram","🔥 Excited","South Indian",8.3),("Leo","🔥 Excited","South Indian",7.5),
("Master","🔥 Excited","South Indian",7.3),("Sarkar","🔥 Excited","South Indian",6.8),
("Saaho","🔥 Excited","South Indian",5.0),("Theri","🔥 Excited","South Indian",7.4),

# Romantic
("96","❤️ Romantic","South Indian",8.5),("Sita Ramam","❤️ Romantic","South Indian",8.2),
("Geetha Govindam","❤️ Romantic","South Indian",7.7),("Majili","❤️ Romantic","South Indian",7.2),
("Ye Maaya Chesave","❤️ Romantic","South Indian",7.7),("Love Today","❤️ Romantic","South Indian",8.0),
("OK Kanmani","❤️ Romantic","South Indian",7.4),("Dear Comrade","❤️ Romantic","South Indian",7.3),
("Hridayam","❤️ Romantic","South Indian",8.1),("Premam","❤️ Romantic","South Indian",8.3),

# Emotional
("Jai Bhim","😢 Emotional","South Indian",8.8),("Asuran","😢 Emotional","South Indian",8.4),
("Visaranai","😢 Emotional","South Indian",8.4),("Karnan","😢 Emotional","South Indian",8.0),
("Peranbu","😢 Emotional","South Indian",8.7),("Super Deluxe","😢 Emotional","South Indian",8.4),
("Uyare","😢 Emotional","South Indian",8.0),("Charlie","😢 Emotional","South Indian",8.1),
("Bangalore Days","😢 Emotional","South Indian",8.3),("Take Off","😢 Emotional","South Indian",8.1),

# Curious
("Super Deluxe","🧠 Curious","South Indian",8.4),("Vikram Vedha","🧠 Curious","South Indian",8.3),
("Ratsasan","🧠 Curious","South Indian",8.3),("Anniyan","🧠 Curious","South Indian",8.2),
("Game Over","🧠 Curious","South Indian",7.1),("Eega","🧠 Curious","South Indian",7.7),
("Pizza","🧠 Curious","South Indian",7.9),("Lucia","🧠 Curious","South Indian",8.3),
("U Turn","🧠 Curious","South Indian",7.1),("Agent Sai","🧠 Curious","South Indian",8.0),

# Dark
("Kantara","🌑 Dark","South Indian",8.3),("KGF","🌑 Dark","South Indian",8.2),
("Arjun Reddy","🌑 Dark","South Indian",8.0),("Vada Chennai","🌑 Dark","South Indian",8.5),
("Mahaan","🌑 Dark","South Indian",7.6),("Kaithi","🌑 Dark","South Indian",8.5),
("Thani Oruvan","🌑 Dark","South Indian",8.4),("Kurup","🌑 Dark","South Indian",7.0),
("Lucifer","🌑 Dark","South Indian",7.5),("Jigarthanda","🌑 Dark","South Indian",8.3),
]

df = pd.DataFrame(data, columns=["title","mood","language","rating"])

# Button
if st.button("✨ Show Movies"):
    if name and selected_mood and selected_lang:

        st.markdown(
            f"<div class='result-box'>👋 Hey <b>{name}</b>, here are your {selected_lang} movies:</div>",
            unsafe_allow_html=True
        )

        filtered = df[
            (df['mood'] == selected_mood) &
            (df['language'] == selected_lang)
        ].sort_values(by="rating", ascending=False)

        for _, row in filtered.iterrows():
            st.markdown(
                f"<div class='movie'>👉 {row['title']} ⭐ {row['rating']}</div>",
                unsafe_allow_html=True
            )

    else:
        st.warning("⚠️ Please fill all fields")