import streamlit as st
from Crypto.Cipher import AES
import base64

# --- Styling Baby Pink + Hiasan ---
st.markdown("""
    <style>
    body {
        background-color: #ffe6f2; /* baby pink background */
    }
    .main {
        background-color: #ffe6f2;
    }
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(180deg, #ffe6f2 0%, #fff0f6 100%);
    }
    [data-testid="stHeader"] {
        background: transparent;
    }
    [data-testid="stToolbar"] {display: none;}

    .emoji-decoration-left {
        position: fixed;
        left: 5px;
        top: 50%;
        transform: translateY(-50%);
        font-size: 2rem;
        writing-mode: vertical-rl;
        text-orientation: mixed;
    }

    .emoji-decoration-right {
        position: fixed;
        right: 5px;
        top: 50%;
        transform: translateY(-50%);
        font-size: 2rem;
        writing-mode: vertical-rl;
        text-orientation: mixed;
    }

    /* Button styling */
    div.stButton > button {
        background-color: #ffb6c1;  /* soft pink */
        color: white;
        border-radius: 10px;
        border: none;
        padding: 0.6rem 1.2rem;
        font-weight: bold;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        background-color: #ff99b6;
        color: white;
    }
    </style>

    <div class="emoji-decoration-left">🌸🌼🍃🌸🌼🍃</div>
    <div class="emoji-decoration-right">🍃🌼🌸🍃🌼🌸</div>
""", unsafe_allow_html=True)


# --- AES Helper ---
def pad(text):
    while len(text) % 16 != 0:
        text += ' '
    return text

def encrypt_message(message, key):
    key = pad(key)[:16].encode('utf-8')
    cipher = AES.new(key, AES.MODE_ECB)
    encrypted = cipher.encrypt(pad(message).encode('utf-8'))
    return base64.b64encode(encrypted).decode('utf-8')

def decrypt_message(encrypted_message, key):
    key = pad(key)[:16].encode('utf-8')
    cipher = AES.new(key, AES.MODE_ECB)
    decrypted = cipher.decrypt(base64.b64decode(encrypted_message))
    return decrypted.decode('utf-8').strip()


# --- STUDI KASUS 1: Enkripsi & Dekripsi ---
st.title("🔐 Studi Kasus 1 — AES GUI Enkripsi & Dekripsi (Tema Pink Soft)")

tab1, tab2 = st.tabs(["✨ Enkripsi Pesan", "📝 Dekripsi Pesan"])

with tab1:
    msg = st.text_area("Masukkan Pesan 🔸")
    key = st.text_input("Masukkan Kunci (16 karakter) untuk Enkripsi 🔑", type="password")
    if st.button("Enkripsi Sekarang 💖"):
        if msg and key:
            encrypted = encrypt_message(msg, key)
            st.success("Pesan Berhasil Dienkripsi:")
            st.code(encrypted)
        else:
            st.warning("Isi pesan dan kunci dulu ya 🌸")

with tab2:
    enc_msg = st.text_area("Masukkan Pesan Terenkripsi 🔸")
    key2 = st.text_input("Masukkan Kunci (16 karakter) untuk Dekripsi 🔑", type="password")
    if st.button("Dekripsi Sekarang 💖"):
        if enc_msg and key2:
            try:
                decrypted = decrypt_message(enc_msg, key2)
                st.success("Hasil Dekripsi:")
                st.code(decrypted)
            except Exception:
                st.error("Kunci salah atau format terenkripsi tidak valid 😥")
        else:
            st.warning("Isi pesan terenkripsi dan kunci dulu ya 🌼")


# --- STUDI KASUS 4 (contoh tambahan) ---
st.markdown("---")
st.header("📊 Studi Kasus 4 — Analisis Tambahan")
st.write("Bagian ini bisa kamu isi dengan analisis, form, atau fitur lanjutan sesuai kebutuhan 💡")
