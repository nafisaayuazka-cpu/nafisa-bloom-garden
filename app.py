import streamlit as st
import random

st.set_page_config(
    page_title="Nafisa's Bloom Garden",
    page_icon="🌷",
    layout="centered"
)

# background
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to bottom, #ffe0f0, #fff8fc);
}

h1 {
    text-align:center;
    color:#ff4f9a;
}

.game-box {
    background:white;
    padding:20px;
    border-radius:20px;
    text-align:center;
    box-shadow:0px 4px 10px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# title
st.title("🌷 Nafisa's Bloom Garden 🌷")

st.write("Water the flower and make it bloom ✨")

# save progress
if "level" not in st.session_state:
    st.session_state.level = 0

flowers = [
    "🌱",
    "🌿",
    "🪴",
    "🌷",
    "🌸",
    "💐"
]

quotes = [
    "🌸 Every flower blooms differently.",
    "🌷 Keep growing little by little.",
    "💐 Beautiful things take time.",
    "🪻 Growth is still growth."
]

# game display
st.markdown("<div class='game-box'>", unsafe_allow_html=True)

flower = flowers[min(st.session_state.level, len(flowers)-1)]

st.markdown(
    f"<div style='font-size:120px;text-align:center'>{flower}</div>",
    unsafe_allow_html=True
)

progress = st.session_state.level / (len(flowers)-1)

st.progress(progress)

st.markdown("</div>", unsafe_allow_html=True)

# button
if st.button("💧 Water Plant"):
    if st.session_state.level < len(flowers)-1:
        st.session_state.level += 1
        st.balloons()

# final
if st.session_state.level == len(flowers)-1:
    st.success("🌸 Your flower has bloomed!")

# random quote
st.info(random.choice(quotes))

# reset
if st.button("🔄 Restart Garden"):
    st.session_state.level = 0

st.markdown("---")
st.caption("Made with Streamlit 🌷")