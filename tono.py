import streamlit as st

st.set_page_config(page_title="Halo Tono", page_icon="👋", layout="centered")

# Judul di tengah
st.markdown(
    "<h1 style='text-align: center;'>Tombol Halo</h1>",
    unsafe_allow_html=True
)

# Spasi biar tombol agak ke tengah
st.write("")
st.write("")

# Tombol besar di tengah
col1, col2, col3 = st.columns([1,2,1])
with col2:
    if st.button("👉 Tekan Aku 👈", use_container_width=True):
        st.success("Hallo Tono 👋")
        st.balloons()
        st.snow()
