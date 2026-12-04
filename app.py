import streamlit as st
from pathlib import Path
import base64

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Beyond The Stars",
    page_icon="🌟",
    layout="wide"
)

# ==========================================================
# SESSION STATE
# ==========================================================

defaults = {
    "page": 0,
    "stars": [],
    "letter": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================================
# GTA VI / VICE CITY THEME
# ==========================================================
# LOAD GTA CITY BACKGROUND
city_path = Path(__file__).parent / "assets" / "city_bg.jpg"

city_background = base64.b64encode(
    city_path.read_bytes()
).decode("utf-8") if city_path.exists() else ""


st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@300;400;500;600;700&display=swap');

.stApp {
    background-image:
        linear-gradient(
            rgba(10, 5, 25, 0.48),
            rgba(10, 5, 25, 0.58)
        ),
        url("data:image/jpeg;base64,CITY_IMAGE_HERE");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    background-repeat: no-repeat;

    color: white;
    font-family: 'Poppins', sans-serif;
}

header, footer {
    visibility: hidden;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1100px;
}

/* MAIN TITLES */

.main-title {
    font-family: 'Anton', sans-serif;
    font-size: 75px;
    text-align: center;
    color: #ff4f9a;
    letter-spacing: 4px;
    text-shadow:
        4px 4px 0px #00d9ff,
        8px 8px 20px rgba(255, 0, 120, 0.5);
}

.subtitle {
    text-align: center;
    color: #ffd5ed;
    font-size: 17px;
    letter-spacing: 2px;
}

/* GTA TEXT LOGO */

.gta-logo {
    text-align: center;
    line-height: 0.9;
    margin: 30px auto;
    font-family: 'Anton', sans-serif;
    transform: skew(-4deg);
    text-shadow:
        4px 4px 0px #000,
        7px 7px 0px rgba(0, 0, 0, 0.5);
}

.gta-logo-top {
    font-size: 35px;
    color: white;
    letter-spacing: 5px;
}

.gta-logo-bottom {
    font-size: 100px;
    color: #ffffff;
    letter-spacing: 5px;
    -webkit-text-stroke: 2px #111;
}

/* MESSAGE BOXES */

.message-box {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 79, 154, 0.6);
    border-radius: 18px;
    padding: 25px;
    margin: 20px auto;
    max-width: 750px;
    box-shadow: 0 0 25px rgba(255, 79, 154, 0.15);
    color: white;
    text-align: center;
}

.message-box h3 {
    color: #ff79b8;
}

/* SMALL LABEL */

.small-label {
    text-align: center;
    color: #00e5ff;
    font-size: 12px;
    letter-spacing: 4px;
    margin-bottom: 15px;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(90deg, #ff4f9a, #9b4dff);
    color: white;
    border: none;
    border-radius: 30px;
    padding: 12px 28px;
    font-weight: 600;
    transition: 0.3s ease;
}

.stButton > button:hover {
    transform: scale(1.04);
    box-shadow: 0 0 20px rgba(255, 79, 154, 0.6);
    color: white;
}

/* STAR BUTTONS */

div[data-testid="stButton"] {
    text-align: center;
}

/* FLOATING CHARACTERS */

.character-layer {
    position: fixed;
    top: 50%;
    width: 100%;
    pointer-events: none;
    z-index: 0;
}

.character-left {
    position: fixed;
    left: 100px;
    top: 50%;
    transform: translateY(-50%);
    width: 190px;
    animation: float 4s ease-in-out infinite;
}

.character-right {
    position: fixed;
    right: 100px;
    top: 50%;
    transform: translateY(-50%);
    width: 190px;
    animation: float 4s ease-in-out infinite;
    animation-delay: 1s;
}

@keyframes float {
    0% {
        margin-top: 0px;
    }
    50% {
        margin-top: -20px;
    }
    100% {
        margin-top: 0px;
    }
}

@media (max-width: 1100px) {
    .character-layer {
        display: none;
    }
}

/* LETTER */

.letter-box {
    background: rgba(255, 255, 255, 0.95);
    color: #241335;
    border-radius: 15px;
    padding: 35px;
    max-width: 750px;
    margin: auto;
    line-height: 1.9;
    box-shadow: 0 0 30px rgba(255, 79, 154, 0.25);
}

/* FOOTER */

.footer {
    text-align: center;
    color: #c9b8df;
    font-size: 12px;
    margin-top: 50px;
}

</style>
""", unsafe_allow_html=True)
# GTA CITY BACKGROUND
st.markdown(
    """
    <style>
    .stApp {
        background-image:
            linear-gradient(
                rgba(10, 5, 25, 0.48),
                rgba(10, 5, 25, 0.58)
            ),
            url("data:image/jpeg;base64,CITY_IMAGE_HERE");

        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }
    </style>
    """.replace("CITY_IMAGE_HERE", city_background),
    unsafe_allow_html=True
)


# ==========================================================
# FLOATING JASON AND LUCIA
# ==========================================================

assets_folder = Path(__file__).parent / "assets"



jason_path = assets_folder / "jason.png"
lucia_path = assets_folder / "lucia.png"


def display_character(image_path, css_class):
    if image_path.exists():
        with open(image_path, "rb") as image_file:
            encoded = base64.b64encode(image_file.read()).decode()

        st.markdown(
            f"""
            <img class="{css_class}"
            src="data:image/png;base64,{encoded}">
            """,
            unsafe_allow_html=True
        )
        # GTA CITY BACKGROUND
st.markdown(
    """
    <style>
    .stApp {
        background-image:
            linear-gradient(
                rgba(10, 5, 25, 0.48),
                rgba(10, 5, 25, 0.58)
            ),
            url("data:image/jpeg;base64,CITY_IMAGE_HERE");

        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }
    </style>
    """.replace("CITY_IMAGE_HERE", city_background),
    unsafe_allow_html=True
)


st.markdown('<div class="character-layer"></div>', unsafe_allow_html=True)

display_character(jason_path, "character-left")
display_character(lucia_path, "character-right")


# ==========================================================
# GTA SAN ANDREAS SOUNDTRACK
# ==========================================================

with st.expander("🎵 Play GTA San Andreas Theme"):

    audio_path = assets_folder / "san_andreas_theme.mp3"

    if audio_path.exists():
        st.audio(str(audio_path))
    else:
        st.warning("Music file not found!")

# ==========================================================
# PAGE 1 — WELCOME
# ==========================================================

if st.session_state.page == 0:

    st.markdown(
        '<div class="small-label">SOMETHING A LITTLE DIFFERENT</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="gta-logo">
        <div class="gta-logo-top">GRAND THEFT</div>
        <div class="gta-logo-bottom">AUTO</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="subtitle">A little corner of the universe, just for you.</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="message-box">
        <h3>Hey, Susobhon Bruhh!(cheerss first🍻!!)</h3>
        <p>
            Welcome to your own little world.
            Something special is waiting for you.
        </p>
        <p>
            So take a deep breath, relax and enjoy this little journey!
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        if st.button("Begin your little journey ✦", use_container_width=True):
            st.session_state.page = 1
            st.rerun()


# ==========================================================
# PAGE 2 — HIDDEN STARS
# ==========================================================

elif st.session_state.page == 1:

    st.markdown(
        '<div class="small-label">YOUR LITTLE REMINDERS</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-title">HIDDEN STARS ✦</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Three little reminders for you.</div>',
        unsafe_allow_html=True
    )

    stars = [
        (
            "Believe in yourself!(🍺 Beer-Confidence: Believe in your efforts and celebrate how far you've come.)",
            "You've come further more than you realise. "
            "Don't ever underestimate the effort that brought you here 🔪.",
            "🥀"
        ),
        (
            "Trust your journey bruhh!(🍸 Vodka — Clarity: Stay focused and trust your own timeline)",
            "You hve came a far way though! Everyone has their own timeline. "
            "You don't need to have figured out everything right now "
            "so just be cool n calm! ;)",
            "🌟"
        ),
        (
            "Keep moving forward(🥃 Whiskey — Growth: Become wiser and stronger through experience.)",
            "Even when something feels difficult, remember that one tough "
            "moment doesn't define your ability! 🤜🤛",
            "🥂"
        )
    ]

    for index, (heading, message, emoji) in enumerate(stars):

        st.markdown(f"""
        <div class="message-box">
            <h3>{emoji} {heading}</h3>
            <p>{message}</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            f"✦ Star {index + 1}",
            key=f"star_{index}",
            use_container_width=True
        ):
            if index not in st.session_state.stars:
                st.session_state.stars.append(index)

            st.rerun()

    st.markdown(
        f"<p style='text-align:center;color:#00e5ff;'>"
        f"{len(st.session_state.stars)} / 3 stars discovered ✦"
        f"</p>",
        unsafe_allow_html=True
    )

    if len(st.session_state.stars) == 3:

        st.success("You've discovered all three stars! ✨")

        if st.button("Continue ➜", use_container_width=True):
            st.session_state.page = 2
            st.rerun()


# ==========================================================
# PAGE 3 — MOTIVATION
# ==========================================================

elif st.session_state.page == 2:

    st.markdown(
        '<div class="small-label">A LITTLE MOTIVATION</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-title">KEEP GOING!</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="message-box">
        <h2 style="color:#00e5ff;">
            “You don't have to be perfect.
            You just have to give it your best.”
        </h2>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
    """
    <div class="message-box">
        <h3>And listen, bruhh! ❤️</h3>

        I know things might not always go according to plan.
        There will be days when everything feels confusing
        and nothing seems to work.


        But don't let one bad day make you question your abilities.
        Keep learning, keep improving and keep believing in yourself.


        Especially with your F1 3rd Sem!
        Give it your best shot. You've got this! 🏁

    </div>
    """,
    unsafe_allow_html=True
)
    if st.button("Next ➜", use_container_width=True):
        st.session_state.page = 3
        st.rerun()


# ==========================================================
# PAGE 4 — PERSONAL LETTER
# ==========================================================

elif st.session_state.page == 3:

    st.markdown(
        '<div class="small-label">SOMETHING FROM THE HEART</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-title">A LITTLE LETTER🥀</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.letter:

        st.markdown("""
        <div class="message-box">
            <h3>Something is waiting for you...</h3>
            <p>
                A little message, written just for you.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open your little letter 💌", use_container_width=True):
            st.session_state.letter = True
            st.rerun()

    else:

        st.markdown("""
        <div class="letter-box">

        <h2>Hey Susobhon! </h2>

        <p>
        Soooo, here we are!
        I just wanted to take a moment to remind you how much
        potential you have.
        </p>

        <p>
        I hope you never stop believing in yourself,
        even when things get difficult.
        You deserve all the good things that are coming your way.
        </p>

        <p>
        Keep smiling, keep growing and never forget to enjoy
        the little moments along the way.
        </p>

        <p>
        And obviously, don't forget to stay the same crazy person
        you are! 😂
        </p>

        <h3>Take care, bruhh! 🥂</h3>

        </div>
        """, unsafe_allow_html=True)

        if st.button("Continue ➜", use_container_width=True):
            st.session_state.page = 4
            st.rerun()


# ==========================================================
# PAGE 5 — FINAL SURPRISE
# ==========================================================

elif st.session_state.page == 4:

    st.markdown(
        '<div class="small-label">THIS IS YOUR MOMENT</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-title">ALL THE BEST!</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="message-box">

        
            For Susobhon Das! ;)
            

        
            “The stars don't compete with each other to shine.
            Neither should you.”
        

        
            Keep chasing your dreams.
            Keep believing in yourself.
            And never let anyone make you feel that you're not capable
            of achieving something.
        

        
            YOUR TIME TO SHINE! ✨
        

        
            Wishing you all the success and happiness ahead.
        

        You've got this, bruhh! 🥂

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("↻ Replay the journey", use_container_width=True):

        st.session_state.page = 0
        st.session_state.stars = []
        st.session_state.letter = False

        st.rerun()


# ==========================================================
# FOOTER
# ==========================================================

st.markdown("""
<div class="footer">
    MADE WITH ❤️ JUST FOR YOU
</div>
""", unsafe_allow_html=True)
