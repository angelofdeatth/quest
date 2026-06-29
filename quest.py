import streamlit as st
import random

st.set_page_config(page_title="Наследие", layout="centered")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Merriweather&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #1a2f1f 0%, #0f1f14 100%);
        font-family: 'Merriweather', serif;
    }
    
    .title-main {
        font-family: 'Playfair Display', serif;
        color: #d4af37;
        text-align: center;
        font-size: 4rem;
        text-shadow: 3px 3px 12px rgba(0,0,0,0.9);
        margin-bottom: 2rem;
        margin-top: 2rem;
    }
    
    .story-text {
        background: rgba(244, 228, 193, 0.1);
        border-left: 6px solid #d4af37;
        padding: 2.5rem;
        border-radius: 12px;
        color: #e8dcc4;
        font-size: 1.3rem;
        line-height: 2;
        margin: 2rem 0;
    }
    
    .inventory-box {
        background: rgba(212, 175, 55, 0.2);
        border: 3px solid #d4af37;
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1.5rem 0;
        font-size: 1.2rem;
    }
    
    .ending-good {
        background: linear-gradient(135deg, #2d5016 0%, #1a3d0a 100%);
        border: 4px solid #d4af37;
        border-radius: 20px;
        padding: 3rem;
        text-align: center;
        color: #e8dcc4;
        margin: 2rem 0;
    }
    
    .ending-bad {
        background: linear-gradient(135deg, #5c1a1a 0%, #2d0a0a 100%);
        border: 4px solid #8b0000;
        border-radius: 20px;
        padding: 3rem;
        text-align: center;
        color: #e8dcc4;
        margin: 2rem 0;
    }
    
    .puzzle-box {
        background: rgba(138, 43, 226, 0.15);
        border: 3px solid #8a2be2;
        border-radius: 15px;
        padding: 2rem;
        margin: 2rem 0;
        text-align: center;
    }
    
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #d4af37 0%, #8b7020 100%);
        color: #1a2f1f;
        font-weight: bold;
        font-size: 1.3rem;
        border: none;
        border-radius: 12px;
        padding: 1.2rem;
        margin: 0.8rem 0;
        transition: all 0.3s;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #e8c547 0%, #a8892a 100%);
        transform: translateY(-3px);
        box-shadow: 0 6px 16px rgba(212, 175, 55, 0.5);
    }
    
    hr {
        border-color: #d4af37;
        opacity: 0.4;
        margin: 2rem 0;
    }
    
    h1, h2 {
        font-size: 2.5rem !important;
        margin: 1.5rem 0;
    }
    
    b, strong {
        color: #d4af37;
        font-size: 1.1em;
    }
</style>
""", unsafe_allow_html=True)

def init_state():
    if 'scene' not in st.session_state:
        st.session_state.scene = 'start'
    if 'inventory' not in st.session_state:
        st.session_state.inventory = []
    if 'flags' not in st.session_state:
        st.session_state.flags = {}
    if 'attempts' not in st.session_state:
        st.session_state.attempts = 0

def add_item(item):
    if item not in st.session_state.inventory:
        st.session_state.inventory.append(item)

def remove_item(item):
    if item in st.session_state.inventory:
        st.session_state.inventory.remove(item)

def has_item(item):
    return item in st.session_state.inventory

def set_flag(flag_name, value=True):
    st.session_state.flags[flag_name] = value

def get_flag(flag_name):
    return st.session_state.flags.get(flag_name, False)

def go_to(scene_name):
    st.session_state.scene = scene_name

def restart():
    st.session_state.scene = 'start'
    st.session_state.inventory = []
    st.session_state.flags = {}
    st.session_state.attempts = 0

def show_inventory():
    if st.session_state.inventory:
        items_display = " | ".join(st.session_state.inventory)
        st.markdown(f"""
        <div class="inventory-box">
            <b>📦 ИНВЕНТАРЬ:</b> {items_display}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="inventory-box">
            <b>📦 ИНВЕНТАРЬ:</b> Пусто
        </div>
        """, unsafe_allow_html=True)

def scene_start():
    st.markdown('<h1 class="title-main">🦉 НАСЛЕДИЕ</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 ЭКРАН 1: ЧИТАЛЬНЫЙ ЗАЛ</b><br><br>
    Вы — студент, который засиделся в университетской библиотеке и не заметили, как её закрыли. 
    Свет погас, двери заперты. В тишине вы слышите странный звук — то ли шаги, то ли скрип старой мебели.<br><br>
    В кармане телефона вы нащупываете <b>фонарик</b>. Рядом стоит стол библиотекаря, заваленный старинными книгами и манускриптами.
    В дальнем углу вы замечаете дверь с табличкой "Архив".
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("👣 Пойти на звук шагов в коридор", use_container_width=True):
            go_to('corridor')
            st.rerun()
    with col2:
        if st.button("🔦 Осмотреть стол библиотекаря", use_container_width=True):
            if not has_item("фонарик"):
                add_item("фонарик")
            go_to('desk')
            st.rerun()
    
    if st.button("🚪 Попробовать открыть дверь в архив", use_container_width=True):
        go_to('archive_locked')
        st.rerun()

def scene_corridor():
    st.markdown('<h1 class="title-main">🕯️ ТЁМНЫЙ КОРИДОР</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 ЭКРАН 2: КОРИДОР МЕЖДУ СТЕЛЛАЖАМИ</b><br><br>
    Вы идёте на звук шагов. Коридор тянется в темноту. Впереди приоткрыта дверь в подвал — 
    оттуда доносится холодный воздух и запах сырости.<br><br>
    На стене вы замечаете старинную фреску с изображением совы, держащей в когтях ключ.
    Под фреской — странная надпись: "Мудрость открывает тайны".
    </div>
    """, unsafe_allow_html=True)
    
    show_inventory()
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬇️ Спуститься в подвал", use_container_width=True):
            if has_item("фонарик"):
                go_to('basement')
            else:
                st.error("Слишком темно! Нужен фонарик.")
            st.rerun()
    with col2:
        if st.button("🔍 Осмотреть фреску с совой", use_container_width=True):
            go_to('owl_fresco')
            st.rerun()
    
    if st.button("↩️ Вернуться в читальный зал", use_container_width=True):
        go_to('start')
        st.rerun()

def scene_owl_fresco():
    st.markdown('<h1 class="title-main">🦋 ФРЕСКА С СОВОЙ</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 ТАЙНА ФРЕСКИ</b><br><br>
    Вы внимательно осматриваете фреску. Сова изображена с распростёртыми крыльями, 
    а в её когтях — старинный ключ. При ближайшем рассмотрении вы замечаете, 
    что глаза совы — это углубления, в которые что-то можно вставить.<br><br>
    Рядом с фреской вы находите <b>загадочный медальон</b> с изображением совы.
    </div>
    """, unsafe_allow_html=True)
    
    if not has_item("медальон"):
        add_item("медальон")
        st.success("Вы взяли медальон с совой!")
    
    show_inventory()
    
    if st.button(" Вернуться в коридор", use_container_width=True):
        go_to('corridor')
        st.rerun()

def scene_desk():
    st.markdown('<h1 class="title-main">📖 СТОЛ БИБЛИОТЕКАРЯ</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 ЭКРАН 3: НАХОДКА</b><br><br>
    Включив фонарик, вы освещаете стол. Среди старых журналов вы находите:<br><br>
    🔑 <b>Старинный бронзовый ключ</b> с выгравированной совой.<br>
    🗺️ <b>Пожелтевшую карту библиотеки</b> с пометкой "Тайная комната — за стеллажом №7".<br>
    📜 <b>Записку</b>: "Код от лаборатории — год основания университета (1804)".<br><br>
    На столе также лежит странная <b>шкатулка с замком</b>.
    </div>
    """, unsafe_allow_html=True)
    
    if not has_item("ключ"):
        add_item("ключ")
        add_item("карта")
        add_item("записка")
    
    show_inventory()
    
    if st.button("📦 Открыть шкатулку", use_container_width=True):
        go_to('puzzle_box')
        st.rerun()
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗺️ Идти к стеллажу №7", use_container_width=True):
            go_to('shelf7')
            st.rerun()
    with col2:
        if st.button("🚪 Попробовать дверь в архив", use_container_width=True):
            go_to('archive_locked')
            st.rerun()

def scene_puzzle_box():
    st.markdown('<h1 class="title-main">🔐 ЗАГАДОЧНАЯ ШКАТУЛКА</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="puzzle-box">
    <h3>ГОЛОВОЛОМКА</h3>
    <p>На шкатулке вырезана загадка:</p>
    <p><i>"У меня есть города, но нет домов.<br>
    У меня есть горы, но нет деревьев.<br>
    У меня есть вода, но нет рыб."</i></p>
    <p><b>Что это?</b></p>
    </div>
    """, unsafe_allow_html=True)
    
    answer = st.text_input("Ваш ответ:", key="box_answer")
    
    if st.button("Ответить", use_container_width=True):
        st.session_state.attempts += 1
        if answer.lower() in ["карта", "географическая карта", "карта мира"]:
            add_item("древний амулет")
            set_flag('box_solved', True)
            st.success("Правильно! Шкатулка открывается. Внутри — древний амулет!")
        else:
            st.error("Неправильно. Попробуйте ещё раз.")
    
    show_inventory()
    
    if st.button("🔙 Оставить шкатулку", use_container_width=True):
        go_to('desk')
        st.rerun()

def scene_archive_locked():
    st.markdown('<h1 class="title-main">🚪 ДВЕРЬ В АРХИВ</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 ЗАПЕРТАЯ ДВЕРЬ</b><br><br>
    Дверь в архив заперта на навесной замок. На двери выгравирована сова 
    и надпись: "Только достойные могут войти".<br><br>
    Замок выглядит старинным, но крепким.
    </div>
    """, unsafe_allow_html=True)
    
    show_inventory()
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔑 Использовать бронзовый ключ", use_container_width=True):
            if has_item("ключ"):
                set_flag('archive_opened', True)
                go_to('archive')
            else:
                st.error("У вас нет подходящего ключа!")
            st.rerun()
    with col2:
        if st.button("💥 Попробовать выломать дверь", use_container_width=True):
            go_to('bad_ending_force')
            st.rerun()
    
    if st.button("🔙 Вернуться", use_container_width=True):
        go_to('start')
        st.rerun()

def scene_archive():
    st.markdown('<h1 class="title-main">📚 АРХИВ</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 СТАРИННЫЙ АРХИВ</b><br><br>
    Вы входите в архив. Повсюду стоят стеллажи с древними манускриптами и документами.
    В центре комнаты — большой стол с раскрытой книгой.<br><br>
    На книге изображена та же сова, что и везде. Вы читаете: 
    "Орден Совы хранит знания веков. Лишь мудрейшие найдут путь к истине."<br><br>
    Среди книг вы находите <b>старинный дневник</b> основателя университета.
    </div>
    """, unsafe_allow_html=True)
    
    if not has_item("дневник"):
        add_item("дневник")
    
    show_inventory()
    
    if st.button("📖 Прочитать дневник", use_container_width=True):
        go_to('diary_read')
        st.rerun()
    
    if st.button("🔍 Искать тайный проход", use_container_width=True):
        if has_item("карта"):
            go_to('secret_passage')
        else:
            st.error("Вы не знаете, где искать...")
        st.rerun()
    
    if st.button("🔙 Вернуться", use_container_width=True):
        go_to('start')
        st.rerun()

def scene_diary_read():
    st.markdown('<h1 class="title-main">📜 ДНЕВНИК ОСНОВАТЕЛЯ</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 ТАЙНА ОРДЕНА</b><br><br>
    Вы читаете дневник основателя университета 1804 года:<br><br>
    <i>"Мы, члены Ордена Совы, создали это хранилище знаний. 
    Тайная комната за стеллажом №7 содержит артефакты древних цивилизаций.
    Код от лаборатории — 1804.<br><br>
    Тот, кто найдёт все три артефакта (ключ, медальон, амулет), 
    сможет войти в святилище и получить знание веков."</i><br><br>
    В конце дневника — схема тайного хода!
    </div>
    """, unsafe_allow_html=True)
    
    set_flag('diary_read', True)
    
    if st.button("🔙 Закрыть дневник", use_container_width=True):
        go_to('archive')
        st.rerun()

def scene_basement():
    st.markdown('<h1 class="title-main">🕳️ ПОДВАЛ</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 ТЁМНЫЙ ПОДВАЛ</b><br><br>
    С фонариком вы спускаетесь в подвал. Здесь холодно и сыро. 
    Вдоль стен стоят старые бочки и ящики.<br><br>
    В углу вы замечаете <b>старинную лабораторию</b> с кодовым замком на двери.
    Рядом — ржавый сундук.
    </div>
    """, unsafe_allow_html=True)
    
    show_inventory()
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔐 Ввести код лаборатории", use_container_width=True):
            go_to('lab_code')
            st.rerun()
    with col2:
        if st.button("📦 Открыть сундук", use_container_width=True):
            if not has_item("отвёртка"):
                add_item("отвёртка")
                st.success("Вы нашли отвёртку!")
            st.rerun()
    
    if st.button("🔙 Вернуться наверх", use_container_width=True):
        go_to('corridor')
        st.rerun()

def scene_lab_code():
    st.markdown('<h1 class="title-main">🔐 ЛАБОРАТОРИЯ</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="puzzle-box">
    <h3>КОДОВЫЙ ЗАМОК</h3>
    <p>На двери лаборатории кодовый замок с 4 цифрами.</p>
    <p>Вспомните записку со стола библиотекаря...</p>
    </div>
    """, unsafe_allow_html=True)
    
    code = st.text_input("Введите 4-значный код:", key="lab_code", max_chars=4)
    
    if st.button("Открыть", use_container_width=True):
        if code == "1804":
            set_flag('lab_opened', True)
            go_to('laboratory')
        else:
            st.error("Неправильный код!")
        st.rerun()
    
    if st.button("🔙 Отменить", use_container_width=True):
        go_to('basement')
        st.rerun()

def scene_laboratory():
    st.markdown('<h1 class="title-main">⚗️ ТАЙНАЯ ЛАБОРАТОРИЯ</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 ЛАБОРАТОРИЯ ОРДЕНА</b><br><br>
    Вы входите в тайную лабораторию. На столах — старинные приборы, 
    колбы с неизвестными веществами, чертежи.<br><br>
    На стене — портрет основателя университета с орденом Совы на груди.
    В центре комнаты — алтарь с тремя углублениями в форме совы.<br><br>
    Рядом записка: "Поместите три артефакта, чтобы открыть святилище".
    </div>
    """, unsafe_allow_html=True)
    
    show_inventory()
    
    if st.button("✨ Поместить артефакты на алтарь", use_container_width=True):
        if has_item("ключ") and has_item("медальон") and has_item("древний амулет"):
            go_to('shrine')
        else:
            st.error("У вас нет всех артефактов! Нужны: ключ, медальон и амулет.")
        st.rerun()
    
    if st.button("🔙 Выйти", use_container_width=True):
        go_to('basement')
        st.rerun()

def scene_shrine():
    st.markdown('<h1 class="title-main">🏛️ СВЯТИЛИЩЕ ОРДЕНА</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 ФИНАЛ</b><br><br>
    Вы помещаете три артефакта в углубления. Раздаётся тихий щелчок, 
    и стена позади алтаря начинает медленно отъезжать в сторону.<br><br>
    За ней — святилище Ордена Совы. Золотые книги, древние свитки, 
    артефакты забытых цивилизаций.<br><br>
    На троне сидит фигура в мантии. Это призрак основателя университета.
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("👤 Заговорить с призраком", use_container_width=True):
        go_to('final_speech')
        st.rerun()

def scene_final_speech():
    st.markdown('<h1 class="title-main">👁️ ВСТРЕЧА С ОСНОВАТЕЛЕМ</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 НАГРАДА</b><br><br>
    Призрак поднимает голову и говорит:<br><br>
    <i>"Достойный искатель! Ты прошёл все испытания и нашёл наследие Ордена Совы.
    Эти знания теперь твои. Используй их мудро, чтобы просветить других."</i><br><br>
    Призрак исчезает, оставляя вам <b>Золотую книгу мудрости</b>.<br><br>
    Вы понимаете, что нашли не просто выход — вы стали частью чего-то большего.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="ending-good">
    <h2>🏆 ИСТИННАЯ КОНЦОВКА!</h2>
    <p>Вы раскрыли тайну Ордена Совы и получили древние знания.</p>
    <p>Теперь вы — хранитель наследия!</p>
    <p><b>🦉✨ ПОЗДРАВЛЯЕМ! ✨📚</b></p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🔄 Начать заново", use_container_width=True):
        restart()
        st.rerun()

def scene_shelf7():
    st.markdown('<h1 class="title-main">📚 СТЕЛЛАЖ №7</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 ТАЙНЫЙ ПРОХОД</b><br><br>
    Следуя карте, вы находите стеллаж №7. Осматривая его, 
    вы замечаете, что одна из книг выступает больше других.<br><br>
    Это книга с изображением совы. Вы тянетесь к ней...
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📖 Вытянуть книгу", use_container_width=True):
            go_to('secret_passage')
            st.rerun()
    with col2:
        if st.button("🔍 Осмотреть внимательнее", use_container_width=True):
            if has_item("медальон"):
                st.success("Вы замечаете углубление в форме медальона!")
                set_flag('medalion_slot_found', True)
            st.rerun()
    
    if st.button("🔙 Вернуться", use_container_width=True):
        go_to('desk')
        st.rerun()

def scene_secret_passage():
    st.markdown('<h1 class="title-main">🚪 ТАЙНЫЙ ПРОХОД</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    <div class="story-text">
    <b>📍 СКРЫТЫЙ ПУТЬ</b><br><br>
    Стеллаж сдвигается в сторону, открывая узкий проход. 
    Вы входите в него с фонариком.<br><br>
    Коридор ведёт вниз. В конце вы видите свет — 
    это выход во внутренний двор университета!
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🌟 Выйти во двор", use_container_width=True):
            go_to('good_ending_simple')
            st.rerun()
    with col2:
        if st.button("🔍 Исследовать дальше", use_container_width=True):
            if has_item("дневник"):
                go_to('shrine')
            else:
                st.error("Вы заблудились... Лучше вернуться.")
            st.rerun()

def scene_good_ending_simple():
    st.markdown('<h1 class="title-main">🌅 СВОБОДА</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="ending-good">
    <h2>✅ ХОРОШАЯ КОНЦОВКА</h2>
    <p>Вы выбрались из библиотеки через тайный проход!</p>
    <p>Свежий утренний воздух наполняет ваши лёгкие.</p>
    <p>Вы раскрыли часть тайны, но не всю...</p>
    <p><b>Пройдите полный квест для истинной концовки!</b></p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🔄 Начать заново", use_container_width=True):
        restart()
        st.rerun()

def scene_bad_ending_force():
    st.markdown('<h1 class="title-main">🚨 ПЛОХАЯ КОНЦОВКА</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="ending-bad">
    <h2>ВАС ПОЙМАЛИ!</h2>
    <p>Вы пытаетесь выломать дверь. Раздаётся оглушительный вой сирены. 
    Через 2 минуты прибывает охрана.</p>
    <p>Вас задерживают за попытку взлома. 
    <b>Провал! 👮</b></p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🔄 Начать заново", use_container_width=True):
        restart()
        st.rerun()

init_state()

scenes = {
    'start': scene_start,
    'corridor': scene_corridor,
    'owl_fresco': scene_owl_fresco,
    'desk': scene_desk,
    'puzzle_box': scene_puzzle_box,
    'archive_locked': scene_archive_locked,
    'archive': scene_archive,
    'diary_read': scene_diary_read,
    'basement': scene_basement,
    'lab_code': scene_lab_code,
    'laboratory': scene_laboratory,
    'shrine': scene_shrine,
    'final_speech': scene_final_speech,
    'shelf7': scene_shelf7,
    'secret_passage': scene_secret_passage,
    'good_ending_simple': scene_good_ending_simple,
    'bad_ending_force': scene_bad_ending_force,
}

scenes[st.session_state.scene]()