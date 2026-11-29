
import streamlit as st

st.set_page_config(
    page_title="Beyond the Stars",
    page_icon="🌌",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ---------- SESSION STATE ----------

defaults = {
    "page": 0,
    "stars": [],
    "letter": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------- CUSTOM DESIGN ----------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&family=Inter:wght@300;400;500&display=swap');

.stApp {
    background: radial-gradient(ellipse at top,
    #1c3155 0%, #0b172d 50%, #050a16 100%);
    color: #e8edf7;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    max-width: 820px;
    padding-top: 3rem;
    padding-bottom: 4rem;
}

.starfield {
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;
    background-image:
        radial-gradient(2px 2px at 20% 30%, white, transparent),
        radial-gradient(1px 1px at 40% 70%, white, transparent),
        radial-gradient(2px 2px at 70% 20%, #a9caff, transparent),
        radial-gradient(1px 1px at 90% 60%, white, transparent),
        radial-gradient(2px 2px at 50% 50%, #d7e6ff, transparent);
    background-size: 300px 300px;
    animation: drift 35s linear infinite;
    opacity: .65;
}

@keyframes drift {
    from {transform: translateY(0);}
    to {transform: translateY(-300px);}
}

@keyframes appear {
    from {opacity: 0; transform: translateY(18px);}
    to {opacity: 1; transform: translateY(0);}
}

@keyframes glow {
    0%, 100% {text-shadow: 0 0 12px #8eacdf;}
    50% {text-shadow: 0 0 30px #d3e2ff;}
}

.hero {
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(42px, 8vw, 75px);
    letter-spacing: 5px;
    line-height: 1.15;
    text-align: center;
    color: #eef3ff;
    animation: glow 4s infinite;
}

.heading {
    font-family: 'Cormorant Garamond', serif;
    font-size: 42px;
    color: #e6edf9;
    text-align: center;
    animation: appear 1s ease;
}

.subtitle {
    text-align: center;
    color: #aabbd6;
    font-size: 15px;
    letter-spacing: 1px;
    line-height: 1.9;
}

.gold {
    color: #d9c18c;
}

.small {
    text-align: center;
    font-size: 11px;
    letter-spacing: 3px;
    color: #b9c8e1;
}

.message {
    background: #25213A;
    border: 1px solid rgba(173, 194, 225, .24);
    border-radius: 18px;
    padding: 27px;
    margin: 18px 0;
    color: #dce5f4;
    text-align: center;
    line-height: 2;
    animation: appear 1s ease;
}

.quote {
    font-family: 'Cormorant Garamond', serif;
    font-size: 29px;
    color: #e0cfaa;
    text-align: center;
    line-height: 1.6;
    padding: 30px 10px;
    animation: appear 1s ease;
}

.stButton > button {
    background: linear-gradient(135deg, #263f67, #172a49);
    color: #edf3ff;
    border: 1px solid #6d86ad;
    border-radius: 40px;
    padding: 13px 24px;
    font-size: 14px;
    transition: all .3s ease;
    width: 100%;
}

.stButton > button:hover {
    background: #405b80;
    border-color: #d9c18c;
    color: white;
    transform: translateY(-3px);
}

hr {
    border-color: rgba(180, 200, 230, .2);
}
</style>

<div class="starfield"></div>
""", unsafe_allow_html=True)


# ---------- HELPER FUNCTIONS ----------

def heading(title, subtitle=""):
    st.markdown(
        f'<div class="heading">{title}</div>',
        unsafe_allow_html=True
    )
    if subtitle:
        st.markdown(
            f'<p class="subtitle">{subtitle}</p>',
            unsafe_allow_html=True
        )

def card(content):
    content = content.strip().replace("\n", "<br>")
    st.html(f'<div class="message">{content}</div>')
    


# ---------- PAGE 0: WELCOME ----------

if st.session_state.page == 0:

    st.markdown(
        '<p class="small gold">✦ SOMETHING A LITTLE DIFFERENT ✦</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="hero">BEYOND<br>THE STARS</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">A little corner of the universe, just for you.</p>',
        unsafe_allow_html=True
    )

    st.write("")

    card("""
        Hey, Susobhon Bruhh!.

        Before you get busy with everything ahead,
        take a moment.

        There's a little something waiting here for you! ;)
    """)

    st.markdown(
        '<p class="small">NO RUSH. JUST TAKE IT ONE STEP AT A TIME.</p>',
        unsafe_allow_html=True
    )

    if st.button("Begin your little journey ✦"):
        st.session_state.page = 1
        st.rerun()


# ---------- PAGE 1: HIDDEN STARS ----------

elif st.session_state.page == 1:

    heading(
        "Three little reminders",
        "Choose each star. There's a message hidden inside."
    )

    messages = {
        "one": (
            "Believe in yourself!(which I hope you already do🍺)",
            "You've come further more than you realise. "
            "Don't ever underestimate the effort that brought you here 🔪."
        ),
        "two": (
            "Trust your journey bruhh!!",
            "You hve came a far way though! Everyone has their own timeline. "
            "You don't need to have figured out everything right now so just be cool n calm! ;)"
        ),
        "three": (
            "Keep moving forward 🥂",
            "Even when something feels difficult, "
            "remember that one tough moment doesn't define your ability!🤜🤛 "
        
        )
    }

    columns = st.columns(3)

    for i, key in enumerate(messages):
        with columns[i]:
            if st.button(
                ["✦ First Star", "✦ Second Star", "✦ Third Star"][i],
                key=key
            ):
                st.session_state.stars.append(key)

    for key, (title, message) in messages.items():
        if key in st.session_state.stars:
            card(
                f'<span class="gold">{title}</span><br><br>{message}'
            )

    if len(set(st.session_state.stars)) == 3:
        st.success("All three messages discovered!")

        if st.button("Continue your journey →"):
            st.session_state.page = 2
            st.rerun()


# ---------- PAGE 2: MOTIVATION ----------

elif st.session_state.page == 2:

    heading("A moment to breathe",
            "A little reminder before your big day.")

    st.markdown("""
    <div class="quote">
        "You don't have to be perfect.<br>
        You just have to give it your best."
    </div>
    """, unsafe_allow_html=True)

    card("""
        Okay soo the day has come, time to give your best in your F1 3rd Sem wuuu!!.

        It cannot measure your entire potential,
        your curiosity, your determination,
        or everything you are capable of becoming right🫂?

        Walk in with confidence and AURA which u always do!

        Stay calm. Think clearly(and me lol :)).
        And yeahh most important trust yourself✨.
    """)

    if st.button("One last thing... ✦"):
        st.session_state.page = 3
        st.rerun()


# ---------- PAGE 3: PERSONAL LETTER ----------

elif st.session_state.page == 3:

    heading("A note for you, Susobhon",
            "Something I wanted you to know.")

    if not st.session_state.letter:

        card("""
            Not every good wish needs a big speech.

            But sometimes, a few words can make
            an ordinary day a little more special <3🥂!.
        """)

        if st.button("Open your little letter 💌"):
            st.session_state.letter = True
            st.rerun()

    else:

        card("""
            Hey Buddy,

            I know you have an important exam ahead,
            and I just wanted to remind you of something.

            Don't put too much pressure on yourself.
            You've come this far, and that's already
            something worth acknowledging!

            When you sit for your exam, take a deep
            breath and trust what you know. If a
            question feels difficult, don't panic.
            Take your time and try again.(Common I already know you gonna kill it though😭🤌🏻)

            Remember, 
            Your effort, your growth and your
            determination matter much more than
            a single result though!

            I genuinely hope everything goes well
            for you. May all your hard work bring
            you the result you've been hoping for.

            And no matter what, keep believing
            in yourself.

            Wishing you the very best✨LET'S PARTYYYY AFTER 22🍻🍻!!(not bacardi now😞🥀).

            <br>
            <span class="gold">
            A friend who genuinely wishes you well. ✦
            </span>
        """)

        if st.button("See your final surprise →"):
            st.session_state.page = 4
            st.rerun()


# ---------- PAGE 4: FINAL SURPRISE ----------

elif st.session_state.page == 4:

    st.markdown(
        '<p class="small gold">✦ THIS IS YOUR MOMENT ✦</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="hero">ALL THE BEST!</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">For your exam, Susobhon Das.</p>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="quote">
        "The stars don't compete<br>
        with each other to shine.<br>
        Neither should you."
    </div>
    """, unsafe_allow_html=True)

    card("""
        Last but not the least,
        Stay calm. Stay focused.
        Give it everything you've got.

        I hope you walk out of your every exam
        with a smile and a heart full of confidence and beautiful memories🌹💌!

        <br><br>
        <span class="gold">
        YOU'VE GOT THIS, SUSOBHON!! 🌌
        </span>
    """)

    st.markdown(
        '<p class="small">MADE WITH GOOD WISHES, JUST FOR YOU.</p>',
        unsafe_allow_html=True
    )

    if st.button("↻ Experience it again"):
        st.session_state.page = 0
        st.session_state.stars = []
        st.session_state.letter = False
        st.rerun()
