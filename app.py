import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Праздничный день 7 мая", page_icon="🎨", layout="centered")

# --- Стили и анимации ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Gloria+Hallelujah&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@500&display=swap');

body {
    background: linear-gradient(45deg, #fddb92 0%, #d1fdff 100%);
    margin: 0;
    overflow-x: hidden;
}

.stApp {
    font-family: 'Montserrat', sans-serif;
    color: #3e3e3e;
    padding: 40px 20px;
    max-width: 900px;
    margin: auto;
    background: url('https://www.transparenttextures.com/patterns/debut-light.png');
    border-radius: 15px;
    box-shadow: 0 15px 40px rgba(0,0,0,0.15);
    position: relative;
    z-index: 10;
}

/* Заголовок */
h1 {
    font-family: 'Gloria Hallelujah', cursive;
    font-size: 3.8rem;
    color: #be3f3f;
    text-align: center;
    margin-bottom: 10px;
    text-shadow: 1px 1px 3px rgba(255, 255, 255, 0.7);
    letter-spacing: 2px;
}
/* Подзаголовок */
h2 {
    font-weight: 600;
    color: #8a5c2f;
    margin-top: 0;
    text-align: center;
    margin-bottom: 30px;
}

/* Основной текст */
p {
    font-size: 1.25rem;
    line-height: 1.75;
    max-width: 700px;
    margin: 0 auto 25px auto;
    padding: 0 10px;
    color: #4a4a4a;
    background: rgba(255, 255, 255, 0.8);
    border-left: 8px solid #be3f3f;
    border-radius: 8px;
    box-shadow: 2px 2px 6px #ffd3d3;
}

/* Кнопки */
.stButton > button {
    background: linear-gradient(145deg, #ff8a8a, #be3f3f);
    border: none;
    color: white;
    font-weight: 600;
    padding: 12px 30px;
    font-size: 1.1rem;
    border-radius: 35px;
    box-shadow: 0 6px 15px rgba(190, 63, 63, .8);
    cursor: pointer;
    transition: all 0.3s ease;
    margin: 10px auto;
    display: block;
    min-width: 180px;
    text-align: center;
}

.stButton > button:hover {
    background: linear-gradient(145deg, #c53535, #ff5656);
    box-shadow: 0 10px 20px rgba(255, 90, 90, .8);
}

/* Видео */
.stVideo iframe {
    border-radius: 20px;
    box-shadow: 0 6px 20px rgba(190, 63, 63, 0.4);
}

/* Галерея фото */
.gallery {
    display: flex;
    gap: 18px;
    justify-content: center;
    margin-top: 30px;
}
.gallery img {
    border-radius: 15px;
    box-shadow: 0 5px 15px rgba(190, 63, 63, 0.3);
    width: 160px;
    height: 110px;
    object-fit: cover;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    cursor: pointer;
    border: 3px solid transparent;
}
.gallery img:hover {
    transform: scale(1.1);
    box-shadow: 0 8px 24px rgba(190, 63, 63, 0.6);
    border-color: #be3f3f;
}

/* Подвал */
footer {
    text-align: center;
    margin-top: 50px;
    font-size: 0.9rem;
    color: #7a5733;
}

/* Анимация underline для ссылок */
a {
    color: #be3f3f;
    text-decoration: none;
    position: relative;
    font-weight: 600;
}

a::after {
    content: '';
    position: absolute;
    width: 0;
    height: 2px;
    bottom: 0;
    left: 0;
    background-color: #be3f3f;
    transition: width 0.3s;
}

a:hover::after {
    width: 100%;
}

/* Интерактивная секция с цитатой */
.quote-box {
    background: #fff0f0;
    border-left: 6px solid #ff7f7f;
    padding: 20px 25px;
    border-radius: 10px;
    font-style: italic;
    color: #9f4b4b;
    box-shadow: 2px 2px 10px #ffcaca;
    margin: 40px auto;
    max-width: 700px;
    cursor: pointer;
    user-select: none;
    text-align: center;
    font-size: 1.3rem;
    transition: background-color 0.3s ease;
}
.quote-box:hover {
    background-color: #ffe3e3;
}
</style>
""", unsafe_allow_html=True)

# --- Контент страницы ---
st.markdown('<div class="stApp">', unsafe_allow_html=True)

st.title("Поздравляю с 7 мая")

st.markdown("""
<p>В этот особенный день хочется пожелать вам гармонии, вдохновения и множества светлых моментов.</p>

<p>Пусть ваши творческие идеи воплощаются в жизнь, а фотографии отражают вашу уникальную перспективу и красоту мира.</p> 

<p>Желаю крепких, искренних отношений с близкими, а наша дружба пусть остается надёжной и теплой с течением времени.</p>
""", unsafe_allow_html=True)

# Интерактивная цитата
quote = st.empty()
text_variants = [
    "Настоящее искусство — это отражение души.",
    "Фотография — это история, которую мы рассказываем без слов.",
    "Музыка объединяет сердца даже на расстоянии.",
    "Каждый день — шанс создать что-то прекрасное.",
    "Дружба — это дар, который нужно беречь."  
]

import random
def show_quote():
    q = random.choice(text_variants)
    quote.markdown(f'<div class="quote-box" title="Нажмите для нового вдохновения">{q}</div>', unsafe_allow_html=True)

# Показываем цитату при загрузке
show_quote()

if st.button("Нажмите, чтобы увидеть вдохновение заново"):
    show_quote()

# Музыкальный блок
st.write("### Музыкальное настроение")
st.video("https://www.youtube.com/embed/5qap5aO4i9A")  # Лаунж музыка live stream как пример

# Галерея с фотографиями (используем ссылки на изображения)
st.write("### Галерея фотографий")
st.markdown("""
<div class="gallery">
    <img src="https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=160&q=80" alt="photo1" />
    <img src="https://images.unsplash.com/photo-1494526585095-c41746248156?auto=format&fit=crop&w=160&q=80" alt="photo2" />
    <img src="https://images.unsplash.com/photo-1500534623283-312aade485b7?auto=format&fit=crop&w=160&q=80" alt="photo3" />
    <img src="https://images.unsplash.com/photo-1520770316812-c3484a6b88f3?auto=format&fit=crop&w=160&q=80" alt="photo4" />
</div>
""", unsafe_allow_html=True)

# Кнопка с позитивным сообщением
if st.button("Если возникнет грусть, нажмите сюда для поддержки"):
    st.balloons()
    st.success("Всё обязательно наладится. Ты не один(одна).")

st.markdown('<footer>© 2024 Пожелания и вдохновение в этот день</footer>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
