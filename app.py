import streamlit as st

friends = ["ಸೌಜನ್ಯ ಮುಗಳಿಹಾಳ", "ಪ್ರಜ್ಞಾ ಪಾಟೀಲ", "ಪ್ರಿಯಾ ಚೌಗಲಾ"]
options = ["ಹೌದು", "ಇಲ್ಲಾ", "ನೋಡೋಣ"]

st.title("🎬 Toxic Movie Voting System")

if "results" not in st.session_state:
    st.session_state.results = {}

user = st.selectbox("ನಿಮ್ಮ ಹೆಸರನ್ನು ಆಯ್ಕೆ ಮಾಡಿ:", friends)

if user in st.session_state.results:
    st.warning("⚠️ ನೀವು ಈಗಾಗಲೇ vote ಮಾಡಿದ್ದಾರೆ!")
else:
    st.write("### ನೀವು Toxic Movie ಯನ್ನು ವೀಕ್ಷಿಸಲು ಬರುತ್ತೀರಾ?")
    vote = st.radio("ನಿಮ್ಮ ಆಯ್ಕೆ:", options)

    if st.button("Vote ಸಲ್ಲಿಸಿ"):
        st.session_state.results[user] = vote
        st.success("✅ Vote ಯಶಸ್ವಿಯಾಗಿ ದಾಖಲಾಗಿದೆ!")

if len(st.session_state.results) > 0:
    st.write("## 📊 Current Results")
    
    count = {option: 0 for option in options}
    for v in st.session_state.results.values():
        count[v] += 1

    st.bar_chart(count)
