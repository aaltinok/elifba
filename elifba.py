import random
import streamlit as st

# ==============================================================================
# SİSTEM YAPILANDIRMASI VE GÖRSEL STİLLER (KARANLIK BİLİMSEL TEMA)
# ==============================================================================
st.set_page_config(
    page_title="Algoritmik Kur'an İşletim Sistemi v2.0",
    page_icon="🤖",
    layout="wide",
)

# ==============================================================================
# ÖZEL CSS STİLLERİ (unsafe_allow_html=True ile çalışacak şekilde)
# ==============================================================================
st.markdown("""
<style>
/* KARANLIK BİLİMSEL TEMA */
.stApp {
    background-color: #0a0a0a;
    background-image: 
        radial-gradient(ellipse at 10% 20%, #1a1a2e 0%, transparent 50%),
        radial-gradient(ellipse at 90% 80%, #16213e 0%, transparent 50%),
        radial-gradient(ellipse at 50% 50%, #0f3460 0%, transparent 70%);
}

/* ANA BAŞLIK */
.main-title {
    font-size: 42px !important;
    font-weight: 700 !important;
    background: linear-gradient(135deg, #00d4ff 0%, #7b2ffc 50%, #ff6b6b 100%);
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    text-shadow: 0 0 40px rgba(0, 212, 255, 0.2);
    text-align: center;
    padding: 20px 0;
    border-bottom: 2px solid rgba(0, 212, 255, 0.1);
    margin-bottom: 30px;
    letter-spacing: 2px;
}

/* ARAPÇA METİN GÖSTERİMİ */
.arabic-main {
    font-size: 90px !important;
    font-family: 'Amiri', 'Traditional Arabic', 'Scheherazade New', serif;
    text-align: center;
    direction: rtl;
    background: linear-gradient(145deg, #1a1a2e, #0f0f1f);
    padding: 30px 20px;
    border-radius: 15px;
    color: #e0e0e0;
    margin: 15px 0px;
    border: 1px solid rgba(0, 212, 255, 0.15);
    box-shadow: 0 0 30px rgba(0, 212, 255, 0.05), inset 0 0 30px rgba(0, 0, 0, 0.5);
    text-shadow: 0 0 20px rgba(0, 212, 255, 0.1);
    transition: all 0.3s ease;
}
.arabic-main:hover {
    border-color: rgba(0, 212, 255, 0.3);
    box-shadow: 0 0 50px rgba(0, 212, 255, 0.1), inset 0 0 30px rgba(0, 0, 0, 0.5);
}

.arabic-word {
    font-size: 70px !important;
    font-family: 'Amiri', 'Traditional Arabic', 'Scheherazade New', serif;
    text-align: center;
    direction: rtl;
    letter-spacing: 2px;
    color: #e0e0e0;
    text-shadow: 0 0 20px rgba(0, 212, 255, 0.1);
}

/* KART YAPILARI */
.scientific-card {
    background: linear-gradient(145deg, #1a1a2e, #0f0f1f);
    padding: 20px;
    border-radius: 12px;
    border: 1px solid rgba(0, 212, 255, 0.1);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
    margin: 10px 0;
    transition: all 0.3s ease;
}
.scientific-card:hover {
    border-color: rgba(0, 212, 255, 0.3);
    box-shadow: 0 8px 32px rgba(0, 212, 255, 0.1);
}

.step-box {
    background: linear-gradient(145deg, #1a1a2e, #0f0f1f);
    padding: 15px 20px;
    border-left: 4px solid #00d4ff;
    border-radius: 8px;
    margin-bottom: 10px;
    color: #c0c0c0;
    font-family: 'Courier New', monospace;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
}
.step-box:hover {
    border-left-color: #7b2ffc;
    background: linear-gradient(145deg, #1f1f3a, #12122a);
}

/* METRİK VE BİLGİ KARTLARI */
.metric-box {
    background: linear-gradient(145deg, #1a1a2e, #0f0f1f);
    padding: 20px;
    border-radius: 12px;
    border: 1px solid rgba(0, 212, 255, 0.1);
    text-align: center;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
}
.metric-box .value {
    font-size: 32px;
    font-weight: 700;
    background: linear-gradient(135deg, #00d4ff, #7b2ffc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.metric-box .label {
    color: #8888aa;
    font-size: 14px;
    margin-top: 5px;
}

/* SIDEBAR ÖZELLEŞTİRMESİ */
.css-1d391kg, .css-163i4r9 {
    background: linear-gradient(180deg, #0a0a0a, #0f0f1f);
    border-right: 1px solid rgba(0, 212, 255, 0.05);
}

/* BUTONLAR */
.stButton > button {
    background: linear-gradient(135deg, #1a1a2e, #0f3460);
    color: #e0e0e0;
    border: 1px solid rgba(0, 212, 255, 0.2);
    border-radius: 8px;
    padding: 10px 24px;
    font-weight: 500;
    transition: all 0.3s ease;
    text-transform: uppercase;
    letter-spacing: 1px;
    font-size: 12px;
    width: 100%;
}
.stButton > button:hover {
    border-color: #00d4ff;
    background: linear-gradient(135deg, #1f1f3a, #0f3460);
    box-shadow: 0 0 30px rgba(0, 212, 255, 0.1);
    transform: translateY(-2px);
}

/* SELECTBOX VE DİĞER INPUTLAR */
.stSelectbox, .stRadio, .stCheckbox {
    background: transparent;
}
.stSelectbox > div > div {
    background: #1a1a2e !important;
    border: 1px solid rgba(0, 212, 255, 0.1) !important;
    border-radius: 8px !important;
    color: #e0e0e0 !important;
}

/* METİN RENKLERİ */
.stMarkdown {
    color: #c0c0c0;
}

/* BAŞLIKLAR */
h1, h2, h3, h4, h5, h6 {
    color: #e0e0e0 !important;
}

/* INFO, SUCCESS, WARNING, ERROR BOXES */
.stAlert {
    background: #1a1a2e !important;
    border: 1px solid rgba(0, 212, 255, 0.1) !important;
    color: #c0c0c0 !important;
}

/* PROGRESS BAR */
.stProgress > div > div {
    background: linear-gradient(90deg, #00d4ff, #7b2ffc, #ff6b6b) !important;
}

/* CODE BLOKLARI */
.stCodeBlock {
    background: #0a0a0a !important;
    border: 1px solid rgba(0, 212, 255, 0.05) !important;
    border-radius: 8px !important;
}

/* METRİK GÖSTERGELERİ */
[data-testid="metric-container"] {
    background: linear-gradient(145deg, #1a1a2e, #0f0f1f);
    border: 1px solid rgba(0, 212, 255, 0.1);
    border-radius: 12px;
    padding: 15px;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
}
[data-testid="metric-container"] > div {
    color: #e0e0e0 !important;
}

/* COLUMN DÜZENLEMELERİ */
.stColumns {
    gap: 20px;
}

/* SCROLLBAR */
::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}
::-webkit-scrollbar-track {
    background: #0a0a0a;
}
::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, #00d4ff, #7b2ffc);
    border-radius: 4px;
}
::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(180deg, #00d4ff, #ff6b6b);
}

/* HARF GÖSTERİM KARTLARI */
.letter-display {
    font-size: 72px !important;
    font-family: 'Amiri', 'Traditional Arabic', 'Scheherazade New', serif;
    text-align: center;
    direction: rtl;
    color: #e0e0e0;
    padding: 20px;
    background: linear-gradient(145deg, #1a1a2e, #0f0f1f);
    border-radius: 12px;
    border: 1px solid rgba(0, 212, 255, 0.1);
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    transition: all 0.3s ease;
}
.letter-display:hover {
    border-color: rgba(0, 212, 255, 0.3);
    transform: scale(1.02);
}

/* SİDEBAR RADIO BUTTON */
.stRadio > div {
    background: transparent !important;
}
.stRadio > div > label {
    color: #8888aa !important;
    transition: all 0.3s ease;
}
.stRadio > div > label:hover {
    color: #e0e0e0 !important;
}
.stRadio > div > label[data-selected="true"] {
    color: #00d4ff !important;
}

/* FLASH CARD STİLLERİ */
.flash-card {
    background: linear-gradient(145deg, #1a1a2e, #0f0f1f);
    border-radius: 20px;
    padding: 40px 20px;
    margin: 20px auto;
    max-width: 450px;
    text-align: center;
    border: 2px solid rgba(0, 212, 255, 0.2);
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5), 
                0 0 40px rgba(0, 212, 255, 0.05);
    transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
    cursor: pointer;
    position: relative;
    overflow: hidden;
}

.flash-card::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle at 30% 30%, 
                rgba(0, 212, 255, 0.03) 0%, 
                transparent 70%);
    animation: rotate 20s linear infinite;
}

@keyframes rotate {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

.flash-card:hover {
    transform: translateY(-10px) scale(1.02);
    border-color: rgba(0, 212, 255, 0.4);
    box-shadow: 0 30px 80px rgba(0, 0, 0, 0.6),
                0 0 60px rgba(0, 212, 255, 0.1);
}

.flash-card .arabic {
    font-size: 120px !important;
    font-family: 'Amiri', 'Traditional Arabic', 'Scheherazade New', serif;
    direction: rtl;
    color: #e0e0e0;
    text-shadow: 0 0 30px rgba(0, 212, 255, 0.2);
    position: relative;
    z-index: 1;
    line-height: 1.2;
    padding: 20px 0;
}

.flash-card .okunus {
    font-size: 32px;
    font-weight: 600;
    color: #00d4ff;
    text-shadow: 0 0 20px rgba(0, 212, 255, 0.3);
    position: relative;
    z-index: 1;
    letter-spacing: 3px;
    margin-top: 10px;
    background: linear-gradient(135deg, #00d4ff, #7b2ffc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.flash-card .info {
    font-size: 16px;
    color: #8888aa;
    position: relative;
    z-index: 1;
    margin-top: 15px;
    border-top: 1px solid rgba(0, 212, 255, 0.1);
    padding-top: 15px;
}

.flash-card .info span {
    display: inline-block;
    margin: 0 10px;
    padding: 5px 15px;
    border-radius: 20px;
    background: rgba(0, 212, 255, 0.05);
    border: 1px solid rgba(0, 212, 255, 0.1);
}

.flash-card .number {
    position: absolute;
    top: 15px;
    right: 20px;
    font-size: 14px;
    color: #444466;
    font-weight: 700;
    z-index: 1;
    background: rgba(0, 0, 0, 0.3);
    padding: 5px 12px;
    border-radius: 20px;
    border: 1px solid rgba(0, 212, 255, 0.1);
}

.flash-card .tip-badge {
    position: absolute;
    top: 15px;
    left: 20px;
    font-size: 11px;
    font-weight: 600;
    color: #00d4ff;
    z-index: 1;
    background: rgba(0, 212, 255, 0.1);
    padding: 5px 15px;
    border-radius: 20px;
    border: 1px solid rgba(0, 212, 255, 0.2);
    text-transform: uppercase;
    letter-spacing: 1px;
}

.flash-card .glow-line {
    position: absolute;
    bottom: 0;
    left: 0;
    width: 100%;
    height: 3px;
    background: linear-gradient(90deg, 
                transparent, 
                #00d4ff, 
                #7b2ffc, 
                #ff6b6b, 
                transparent);
    z-index: 1;
    animation: glowMove 3s linear infinite;
    background-size: 200% 100%;
}

@keyframes glowMove {
    0% { background-position: -200% 0; }
    100% { background-position: 200% 0; }
}

.flash-card .hareke-display {
    position: absolute;
    font-size: 40px;
    color: rgba(0, 212, 255, 0.15);
    z-index: 0;
    font-family: 'Amiri', serif;
}

/* GRID KART STİLLERİ */
.grid-card {
    background: linear-gradient(145deg, #1a1a2e, #0f0f1f);
    border-radius: 15px;
    padding: 20px 10px;
    margin: 5px 0;
    text-align: center;
    border: 1px solid rgba(0, 212, 255, 0.1);
    transition: all 0.3s ease;
    cursor: pointer;
}
.grid-card:hover {
    transform: scale(1.05);
    border-color: rgba(0, 212, 255, 0.3);
    box-shadow: 0 0 30px rgba(0, 212, 255, 0.1);
}

/* FLIP CARD STİLLERİ */
.flip-container {
    perspective: 1000px;
    margin: 20px auto;
    max-width: 450px;
    min-height: 400px;
}

.flip-inner {
    position: relative;
    width: 100%;
    min-height: 400px;
    transition: transform 0.8s cubic-bezier(0.4, 0, 0.2, 1);
    transform-style: preserve-3d;
}

.flip-inner.flipped {
    transform: rotateY(180deg);
}

.flip-front, .flip-back {
    position: absolute;
    width: 100%;
    min-height: 400px;
    backface-visibility: hidden;
    border-radius: 20px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    padding: 40px 20px;
}

.flip-front {
    background: linear-gradient(145deg, #1a1a2e, #0f0f1f);
    border: 2px solid rgba(0, 212, 255, 0.2);
}

.flip-back {
    background: linear-gradient(145deg, #0f0f1f, #1a1a2e);
    border: 2px solid rgba(123, 47, 252, 0.2);
    transform: rotateY(180deg);
}

/* SLIDE ANİMASYONU */
@keyframes slideIn {
    0% { opacity: 0; transform: translateX(30px); }
    100% { opacity: 1; transform: translateX(0); }
}

.slide-card {
    animation: slideIn 0.5s ease;
}

/* ROTATE ANİMASYONU */
@keyframes rotateBg {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

.rotate-bg {
    animation: rotateBg 30s linear infinite;
}
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# SİSTEM BAŞLIĞI
# ==============================================================================
st.markdown('<div class="main-title">⚙️ Algoritmik Kur\'an İşletim Sistemi v2.0</div>', unsafe_allow_html=True)

# ==============================================================================
# VERİ KATMANI (EKSİKSİZ 28 HARF VERİ TABANI)
# ==============================================================================
if "db" not in st.session_state:
    st.session_state.db = {
        "Elif": {
            "yalın": "أ",
            "başta": "أ_",
            "ortada": "_أ_",
            "sonda": "_أ",
            "tip": "İnce",
            "okunusu": "E",
            "bitisir": False,
            "tanım": "Yalın halde sesi yoktur, harekeyle ses kazanır. Med harflerinden biridir.",
            "cikis_noktasi": "Boğaz",
            "sifat": "Hems, Rihavi"
        },
        "Be": {
            "yalın": "ب",
            "başta": "بـ",
            "ortada": "ـبـ",
            "sonda": "ـب",
            "tip": "İnce",
            "okunusu": "B",
            "bitisir": True,
            "tanım": "Altında tek noktası olan, dudak ünsüzüdür. Arapça'nın en temel harflerindendir.",
            "cikis_noktasi": "Dudak",
            "sifat": "Cehr, Şidet"
        },
        "Te": {
            "yalın": "ت",
            "başta": "تـ",
            "ortada": "ـتـ",
            "sonda": "ـت",
            "tip": "İnce",
            "okunusu": "T",
            "bitisir": True,
            "tanım": "Üstünde iki noktası olan, dil ucu harfidir. Dişlerin arasından çıkarılır.",
            "cikis_noktasi": "Diş-Damak",
            "sifat": "Cehr, Şidet"
        },
        "Se": {
            "yalın": "ث",
            "başta": "ثـ",
            "ortada": "ـثـ",
            "sonda": "ـث",
            "tip": "İnce-Peltek",
            "okunusu": "S",
            "bitisir": True,
            "tanım": "Dil ucunu ön dişlerin arasına sıkıştırarak çıkarılan peltek sestir. Peltek harfler grubundadır.",
            "cikis_noktasi": "Diş-Dil",
            "sifat": "Hems, Rihavi"
        },
        "Cim": {
            "yalın": "ج",
            "başta": "جـ",
            "ortada": "ـجـ",
            "sonda": "ـج",
            "tip": "İnce",
            "okunusu": "C",
            "bitisir": True,
            "tanım": "Ortasında tek noktası vardır, başta gövdesi değişir. Damaktan çıkarılan bir sestir.",
            "cikis_noktasi": "Damak",
            "sifat": "Cehr, Şidet"
        },
        "Ha": {
            "yalın": "ح",
            "başta": "حـ",
            "ortada": "ـحـ",
            "sonda": "ـح",
            "tip": "İnce-Boğaz",
            "okunusu": "H",
            "bitisir": True,
            "tanım": "Boğazın ortasından, fısıltılı çıkan temiz bir sestir. Boğaz harflerindendir.",
            "cikis_noktasi": "Boğaz Orta",
            "sifat": "Hems, Rihavi"
        },
        "Hı": {
            "yalın": "خ",
            "başta": "خـ",
            "ortada": "ـخـ",
            "sonda": "ـخ",
            "tip": "Kalın",
            "okunusu": "H",
            "bitisir": True,
            "tanım": "Boğazın üst kısmından hırıltılı şekilde çıkarılan kalın sestir. Kalın harfler grubundadır.",
            "cikis_noktasi": "Boğaz Üst",
            "sifat": "Hems, Rihavi"
        },
        "Dal": {
            "yalın": "د",
            "başta": "د_",
            "ortada": "_د_",
            "sonda": "_د",
            "tip": "İnce",
            "okunusu": "D",
            "bitisir": False,
            "tanım": "Kendinden sonrakine bitişmeyen dil ucu harfidir. Kesme harflerindendir.",
            "cikis_noktasi": "Diş-Damak",
            "sifat": "Cehr, Şidet"
        },
        "Zel": {
            "yalın": "ذ",
            "başta": "ذ_",
            "ortada": "_ذ_",
            "sonda": "_ذ",
            "tip": "İnce-Peltek",
            "okunusu": "Z",
            "bitisir": False,
            "tanım": "Kendinden sonrakine bitişmeyen peltek Z sesidir. Peltek harfler grubundandır.",
            "cikis_noktasi": "Diş-Dil",
            "sifat": "Cehr, Rihavi"
        },
        "Ra": {
            "yalın": "ر",
            "başta": "ر_",
            "ortada": "_ر_",
            "sonda": "_ر",
            "tip": "Dinamik",
            "okunusu": "R",
            "bitisir": False,
            "tanım": "Üstün ve ötrede kalın, esrede ince okunan özel durum harfidir. Titrek bir sestir.",
            "cikis_noktasi": "Damak-Dil",
            "sifat": "Cehr, Beyniyye"
        },
        "Ze": {
            "yalın": "ز",
            "başta": "ز_",
            "ortada": "_ز_",
            "sonda": "_ز",
            "tip": "İnce",
            "okunusu": "Z",
            "bitisir": False,
            "tanım": "Keskin ve net çıkarılan, soluna bitişmeyen ince Z sesidir. Islıklı harflerdendir.",
            "cikis_noktasi": "Diş-Damak",
            "sifat": "Cehr, Rihavi"
        },
        "Sin": {
            "yalın": "س",
            "başta": "سـ",
            "ortada": "ـسـ",
            "sonda": "ـس",
            "tip": "İnce",
            "okunusu": "S",
            "bitisir": True,
            "tanım": "Keskin ve ıslıklı çıkarılan ince S sesidir. Islıklı harfler grubundadır.",
            "cikis_noktasi": "Diş-Damak",
            "sifat": "Hems, Rihavi"
        },
        "Şin": {
            "yalın": "ش",
            "başta": "شـ",
            "ortada": "ـشـ",
            "sonda": "ـش",
            "tip": "İnce",
            "okunusu": "Ş",
            "bitisir": True,
            "tanım": "Üzerinde üç nokta barındıran, sesi ağız içine yayan Ş harfidir. Islıklı harflerdendir.",
            "cikis_noktasi": "Damak",
            "sifat": "Hems, Rihavi"
        },
        "Sad": {
            "yalın": "ص",
            "başta": "صـ",
            "ortada": "ـصـ",
            "sonda": "ـص",
            "tip": "Kalın",
            "okunusu": "S",
            "bitisir": True,
            "tanım": "Dolgun, tok ve kalın bir S sesidir. Kalın harfler grubunun en belirgin örneklerindendir.",
            "cikis_noktasi": "Diş-Damak",
            "sifat": "Cehr, Şidet"
        },
        "Dad": {
            "yalın": "ض",
            "başta": "ضـ",
            "ortada": "ـضـ",
            "sonda": "ـض",
            "tip": "Kalın",
            "okunusu": "D",
            "bitisir": True,
            "tanım": "Dil yanlarının azı dişlere yaslanmasıyla çıkan kalın sestir. Arapça'ya özgü bir harftir.",
            "cikis_noktasi": "Azı Diş-Dil",
            "sifat": "Cehr, Şidet"
        },
        "Tı": {
            "yalın": "ط",
            "başta": "طـ",
            "ortada": "ـطـ",
            "sonda": "ـط",
            "tip": "Kalın",
            "okunusu": "T",
            "bitisir": True,
            "tanım": "Dil ucunun damak kubbesine vurmasıyla çıkan kalın T sesidir. Kalın harflerdendir.",
            "cikis_noktasi": "Damak-Dil",
            "sifat": "Cehr, Şidet"
        },
        "Zı": {
            "yalın": "ظ",
            "başta": "ظـ",
            "ortada": "ـظـ",
            "sonda": "ـظ",
            "tip": "Kalın-Peltek",
            "okunusu": "Z",
            "bitisir": True,
            "tanım": "Hem peltek hem de kalın çıkarılan nadir Z seslerindendir. Karmaşık bir yapıya sahiptir.",
            "cikis_noktasi": "Diş-Dil",
            "sifat": "Cehr, Şidet"
        },
        "Ayn": {
            "yalın": "ع",
            "başta": "عـ",
            "ortada": "ـعـ",
            "sonda": "ـع",
            "tip": "İnce-Boğaz",
            "okunusu": "",
            "bitisir": True,
            "tanım": "Boğazın ortasından sıkılarak çıkarılan çatallı bir ses köküdür. Boğaz harflerinin en önemlisidir.",
            "cikis_noktasi": "Boğaz Orta",
            "sifat": "Cehr, Rihavi"
        },
        "Ğayn": {
            "yalın": "غ",
            "başta": "غـ",
            "ortada": "ـغـ",
            "sonda": "ـغ",
            "tip": "Kalın",
            "okunusu": "Ğ",
            "bitisir": True,
            "tanım": "Gırtlaktan çıkan, yumuşak g sesine benzeyen dolgun harftir. Kalın harfler grubundadır.",
            "cikis_noktasi": "Boğaz Üst",
            "sifat": "Cehr, Rihavi"
        },
        "Fe": {
            "yalın": "ف",
            "başta": "فـ",
            "ortada": "ـفـ",
            "sonda": "ـف",
            "tip": "İnce",
            "okunusu": "F",
            "bitisir": True,
            "tanım": "Üst ön dişlerin alt dudağa değdirilmesiyle çıkarılan F sesidir. Dudak-diş harfidir.",
            "cikis_noktasi": "Dudak-Diş",
            "sifat": "Hems, Rihavi"
        },
        "Kaf": {
            "yalın": "ق",
            "başta": "قـ",
            "ortada": "ـقـ",
            "sonda": "ـق",
            "tip": "Kalın",
            "okunusu": "K",
            "bitisir": True,
            "tanım": "Dil kökünün damak kısmına vurmasıyla oluşan koyu K sesidir. Kalın harflerdendir.",
            "cikis_noktasi": "Damak-Dil",
            "sifat": "Cehr, Şidet"
        },
        "Kef": {
            "yalın": "ك",
            "başta": "كـ",
            "ortada": "ـكـ",
            "sonda": "ـك",
            "tip": "İnce",
            "okunusu": "K",
            "bitisir": True,
            "tanım": "Ağız önünden çıkarılan yumuşak, ince K sesidir. İnce harfler grubundadır.",
            "cikis_noktasi": "Damak-Dil",
            "sifat": "Hems, Şidet"
        },
        "Lam": {
            "yalın": "ل",
            "başta": "لـ",
            "ortada": "ـلـ",
            "sonda": "ـل",
            "tip": "İnce",
            "okunusu": "L",
            "bitisir": True,
            "tanım": "Dil ucunun ön damak tavanına değmesiyle üretilen akıcı L sesidir. Akıcı harflerdendir.",
            "cikis_noktasi": "Damak-Dil",
            "sifat": "Cehr, Rihavi"
        },
        "Mim": {
            "yalın": "م",
            "başta": "مـ",
            "ortada": "ـمـ",
            "sonda": "ـم",
            "tip": "İnce",
            "okunusu": "M",
            "bitisir": True,
            "tanım": "Dudakların birbirine kapanmasıyla elde edilen temel sestir. Dudak harflerindendir.",
            "cikis_noktasi": "Dudak",
            "sifat": "Cehr, Şidet"
        },
        "Nun": {
            "yalın": "ن",
            "başta": "نـ",
            "ortada": "ـنـ",
            "sonda": "ـن",
            "tip": "İnce",
            "okunusu": "N",
            "bitisir": True,
            "tanım": "Üstünde tek noktası bulunan ince genizcil N harfidir. Genizcil harflerdendir.",
            "cikis_noktasi": "Diş-Damak",
            "sifat": "Cehr, Rihavi"
        },
        "Vav": {
            "yalın": "و",
            "başta": "و_",
            "ortada": "_و_",
            "sonda": "_و",
            "tip": "İnce",
            "okunusu": "V",
            "bitisir": False,
            "tanım": "Dudakların ileri doğru büzülmesiyle çıkarılan yuvarlak V sesidir. Med harflerindendir.",
            "cikis_noktasi": "Dudak",
            "sifat": "Cehr, Rihavi"
        },
        "He": {
            "yalın": "ه",
            "başta": "هـ",
            "ortada": "ـهـ",
            "sonda": "ـه",
            "tip": "İnce",
            "okunusu": "H",
            "bitisir": True,
            "tanım": "Göğüs kafesinden derin bir nefes akışıyla gelen yumuşak H sesidir. Nefes harflerindendir.",
            "cikis_noktasi": "Boğaz Alt",
            "sifat": "Hems, Rihavi"
        },
        "Ye": {
            "yalın": "ي",
            "başta": "يـ",
            "ortada": "ـيـ",
            "sonda": "ـي",
            "tip": "İnce",
            "okunusu": "Y",
            "bitisir": True,
            "tanım": "Altında çift noktası bulunan, formu çok değişen Y harfidir. Med harflerindendir.",
            "cikis_noktasi": "Damak-Dil",
            "sifat": "Cehr, Rihavi"
        },
    }

# ==============================================================================
# KELİME VERİ SETİ
# ==============================================================================
if "words_dataset" not in st.session_state:
    st.session_state.words_dataset = {
        "كَتَبَ": [
            {"char": "ك", "hareke": "Üstün", "read": "Ke"},
            {"char": "ت", "hareke": "Üstün", "read": "Te"},
            {"char": "ب", "hareke": "Üstün", "read": "Be"},
        ],
        "رُزِقَ": [
            {"char": "ر", "hareke": "Ötre", "read": "Ru"},
            {"char": "ز", "hareke": "Esre", "read": "Zi"},
            {"char": "ق", "hareke": "Üstün", "read": "Ka"},
        ],
        "خَلَقَ": [
            {"char": "خ", "hareke": "Üstün", "read": "Ha"},
            {"char": "ل", "hareke": "Üstün", "read": "Le"},
            {"char": "ق", "hareke": "Üstün", "read": "Ka"},
        ],
        "سَمِعَ": [
            {"char": "س", "hareke": "Üstün", "read": "Se"},
            {"char": "م", "hareke": "Esre", "read": "Mi"},
            {"char": "ع", "hareke": "Üstün", "read": "A"},
        ],
        "مُحَمَّدٌ": [
            {"char": "م", "hareke": "Ötre", "read": "Mu"},
            {"char": "ح", "hareke": "Üstün", "read": "Ha"},
            {"char": "م", "hareke": "Şedde-Üstün", "read": "Mme"},
            {"char": "د", "hareke": "İki Üstün", "read": "Dün"},
        ],
        "إِنَّا": [
            {"char": "إ", "hareke": "Esre", "read": "İn"},
            {"char": "ن", "hareke": "Şedde-Üstün", "read": "Ne"},
            {"char": "ا", "hareke": "Med", "read": "A"},
        ],
        "اللَّهُ": [
            {"char": "ا", "hareke": "Med", "read": "El"},
            {"char": "ل", "hareke": "Cezim", "read": "L"},
            {"char": "ل", "hareke": "Şedde-Üstün", "read": "Le"},
            {"char": "هُ", "hareke": "Ötre", "read": "Hu"},
        ],
        "بِسْمِ": [
            {"char": "ب", "hareke": "Esre", "read": "Bi"},
            {"char": "س", "hareke": "Cezim", "read": "S"},
            {"char": "م", "hareke": "Esre", "read": "Mi"},
        ],
        "قُلْ": [
            {"char": "ق", "hareke": "Ötre", "read": "Ku"},
            {"char": "ل", "hareke": "Cezim", "read": "L"},
        ],
        "اِقْرَأْ": [
            {"char": "ا", "hareke": "Esre", "read": "İ"},
            {"char": "ق", "hareke": "Cezim", "read": "K"},
            {"char": "ر", "hareke": "Üstün", "read": "Ra"},
            {"char": "أ", "hareke": "Cezim", "read": "E"},
        ],
    }

# ==============================================================================
# SES MOTORU (3'LÜ HİBRİT SİSTEM)
# ==============================================================================
import io
import base64
import random

def ses_olustur_hibrit(text, lang='ar', slow=False):
    """
    3 farklı ses motorunu dener: Google TTS -> ElevenLabs -> Tarayıcı TTS
    
    Args:
        text (str): Okunacak metin
        lang (str): Dil kodu ('ar' Arapça, 'tr' Türkçe)
        slow (bool): Yavaş okuma modu
    
    Returns:
        str: HTML audio/speech tag'i
    """
    results = []
    
    # 1. Google TTS (En kaliteli)
    try:
        from gtts import gTTS
        tts = gTTS(text=text, lang=lang, slow=slow)
        audio_bytes = io.BytesIO()
        tts.write_to_fp(audio_bytes)
        audio_bytes.seek(0)
        audio_base64 = base64.b64encode(audio_bytes.read()).decode()
        
        results.append(f"""
        <div style="margin: 5px 0; padding: 8px; background: rgba(0,212,255,0.05); border-radius: 8px; border-left: 3px solid #00d4ff;">
            <span style="color: #00d4ff; font-size: 12px;">🎵 Google TTS</span>
            <audio controls style="width: 100%; margin-top: 5px;">
                <source src="data:audio/mpeg;base64,{audio_base64}" type="audio/mpeg">
            </audio>
        </div>
        """)
    except Exception as e:
        results.append(f"<div style='color: #666688; font-size: 12px;'>⚠️ Google TTS: {str(e)[:30]}</div>")
    
    # 2. ElevenLabs (En gerçekçi - varsa API key)
    try:
        import requests
        api_key = st.session_state.get("elevenlabs_api_key", "")
        if api_key:
            url = "https://api.elevenlabs.io/v1/text-to-speech/21m00Tcm4TlvDq8ikWAM"
            headers = {
                "xi-api-key": api_key,
                "Content-Type": "application/json"
            }
            data = {
                "text": text,
                "model_id": "eleven_monolingual_v1",
                "voice_settings": {"stability": 0.5, "similarity_boost": 0.5}
            }
            response = requests.post(url, json=data, headers=headers)
            if response.status_code == 200:
                audio_base64 = base64.b64encode(response.content).decode()
                results.append(f"""
                <div style="margin: 5px 0; padding: 8px; background: rgba(123,47,252,0.05); border-radius: 8px; border-left: 3px solid #7b2ffc;">
                    <span style="color: #7b2ffc; font-size: 12px;">🎵 ElevenLabs</span>
                    <audio controls style="width: 100%; margin-top: 5px;">
                        <source src="data:audio/mpeg;base64,{audio_base64}" type="audio/mpeg">
                    </audio>
                </div>
                """)
    except Exception as e:
        pass
    
    # 3. Tarayıcı TTS (Offline yedek)
    escaped_text = text.replace("'", "\\'").replace('"', '\\"')
    js_id = f"speak_{random.randint(1000, 9999)}"
    results.append(f"""
    <div style="margin: 5px 0; padding: 8px; background: rgba(255,107,107,0.05); border-radius: 8px; border-left: 3px solid #ff6b6b;">
        <span style="color: #ff6b6b; font-size: 12px;">🎵 Tarayıcı TTS</span>
        <button onclick="{js_id}()" style="
            background: linear-gradient(135deg, #1a1a2e, #0f3460);
            color: #ff6b6b;
            border: 1px solid rgba(255,107,107,0.2);
            border-radius: 6px;
            padding: 8px 16px;
            cursor: pointer;
            font-size: 12px;
            width: 100%;
            margin-top: 5px;
            transition: all 0.3s ease;
        ">
            🔊 Tarayıcı ile Seslendir
        </button>
        <script>
        function {js_id}() {{
            var utterance = new SpeechSynthesisUtterance('{escaped_text}');
            utterance.lang = '{lang}';
            utterance.rate = 0.9;
            utterance.pitch = 1;
            window.speechSynthesis.speak(utterance);
        }}
        </script>
    </div>
    """)
    
    return "".join(results)

def ses_olustur_tek(text, motor='google', lang='ar', slow=False):
    """
    Tek bir ses motoru ile ses oluşturur.
    
    Args:
        text (str): Okunacak metin
        motor (str): 'google', 'elevenlabs', 'browser'
        lang (str): Dil kodu
        slow (bool): Yavaş okuma
    """
    if motor == 'google':
        try:
            from gtts import gTTS
            tts = gTTS(text=text, lang=lang, slow=slow)
            audio_bytes = io.BytesIO()
            tts.write_to_fp(audio_bytes)
            audio_bytes.seek(0)
            audio_base64 = base64.b64encode(audio_bytes.read()).decode()
            return f"""
            <audio controls autoplay style="width: 100%; margin: 5px 0;">
                <source src="data:audio/mpeg;base64,{audio_base64}" type="audio/mpeg">
            </audio>
            """
        except:
            return f"<div style='color: #ff6b6b;'>Google TTS kullanılamıyor</div>"
    
    elif motor == 'browser':
        escaped_text = text.replace("'", "\\'").replace('"', '\\"')
        return f"""
        <button onclick="speakNow()" style="
            background: linear-gradient(135deg, #1a1a2e, #0f3460);
            color: #ff6b6b;
            border: 1px solid rgba(255,107,107,0.2);
            border-radius: 8px;
            padding: 12px 24px;
            cursor: pointer;
            font-weight: 600;
            width: 100%;
            margin: 5px 0;
        ">
            🔊 Tarayıcı ile Seslendir
        </button>
        <script>
        function speakNow() {{
            var utterance = new SpeechSynthesisUtterance('{escaped_text}');
            utterance.lang = '{lang}';
            utterance.rate = 0.9;
            window.speechSynthesis.speak(utterance);
        }}
        </script>
        """
    
    else:
        return "<div style='color: #ff6b6b;'>Geçersiz ses motoru</div>"

# ==============================================================================
# SİDEBAR MENÜ YÖNETİMİ
# ==============================================================================
st.sidebar.title("🎮 Kontrol Paneli")
st.sidebar.markdown("---")
st.sidebar.markdown("*Karanlık Bilimsel Tema v2.0*")

menu = st.sidebar.radio(
    "Çalıştırmak İstediğiniz Modülü Seçin:",
    [
        "Modül 1: Harf Analiz Laboratuvarı",
        "Modül 2: Ses Simülatörü ve Kurallar",
        "Modül 3: Algoritmik Kelime Ayrıştırıcı",
        "Modül 4: İnteraktif Debugger (Sınav)",
        "Modül 5: İlerleme Logu ve İstatistikler",
        "🃏 Modül 6: Flash Card Sistemi",
        "🎵 Modül 7: Sesli Flash Card Sistemi",  # YENİ
    ],
)
st.sidebar.markdown("---")
st.sidebar.caption("⚡ Sürüm 2.0 | Gelişmiş Algoritmik Çekirdek")

# ==============================================================================
# MODÜL 1: HARF ANALİZ LABORATUVARI
# ==============================================================================
if menu == "Modül 1: Harf Analiz Laboratuvarı":
    st.header("🔬 Harf Analiz Laboratuvarı")
    st.markdown(
        "*Karakter kütüphanesindeki harflerin anatomik bağ pozisyonlarını ve karakteristik yapılarını inceleyin.*"
    )

    selected = st.selectbox("Analiz Edilecek Harf:", list(st.session_state.db.keys()))
    data = st.session_state.db[selected]

    st.markdown("---")
    st.subheader("📐 Moleküler Pozisyon Gösterimi")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(f'<div class="letter-display">{data["yalın"]}</div>', unsafe_allow_html=True)
        st.caption("🧬 Yalın / İzole Hali")

    with c2:
        st.markdown(f'<div class="letter-display">{data["başta"]}</div>', unsafe_allow_html=True)
        st.caption("🔬 Kelime Başındaki Formu")

    with c3:
        st.markdown(f'<div class="letter-display">{data["ortada"]}</div>', unsafe_allow_html=True)
        st.caption("🔭 Kelime Ortasındaki Formu")

    with c4:
        st.markdown(f'<div class="letter-display">{data["sonda"]}</div>', unsafe_allow_html=True)
        st.caption("📡 Kelime Sonundaki Formu")

    st.markdown("---")
    st.subheader("📋 Harf Karakteristik Kartı")

    col_info1, col_info2 = st.columns(2)

    with col_info1:
        st.markdown(f'<div class="scientific-card">📌 <b>Fonetik Yapı:</b> {data["tip"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="scientific-card">📖 <b>Açıklama:</b> {data["tanım"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="scientific-card">🎯 <b>Çıkış Noktası:</b> {data.get("cikis_noktasi", "Belirtilmemiş")}</div>', unsafe_allow_html=True)

    with col_info2:
        if data["bitisir"]:
            st.success("✅ Bitişme Algoritması: Bu harf çift yönlü akışa izin verir, soluna bağlanır.")
            st.markdown(
                '<div class="scientific-card" style="border-left-color: #00ff88;">🔗 Bağlanabilirlik: Aktif</div>',
                unsafe_allow_html=True,
            )
        else:
            st.error("❌ Bitişme Algoritması: Kesinti Noktası! Bu harf kendinden sonra gelen harfe asla bitişmez.")
            st.markdown(
                '<div class="scientific-card" style="border-left-color: #ff4444;">⛔ Bağlanabilirlik: Pasif (Kesici)</div>',
                unsafe_allow_html=True,
            )
        st.markdown(f'<div class="scientific-card">🏷️ <b>Sıfat:</b> {data.get("sifat", "Belirtilmemiş")}</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.caption("🔬 Analiz motoru | Veritabanı: 28 harf | Tüm formlar mevcut")

# ==============================================================================
# MODÜL 2: SES SİMÜLATÖRÜ VE KURALLAR
# ==============================================================================
elif menu == "Modül 2: Ses Simülatörü ve Kurallar":
    st.header("🔊 Ses Derleme ve Fonetik Değişim Motoru")
    st.markdown("*Giriş sinyallerine (Harekeler) göre harflerin çıkış dalga boylarını hesaplayın.*")

    col_ctrl, col_view = st.columns(2)

    with col_ctrl:
        target_harf = st.selectbox("Harf Seçimi:", list(st.session_state.db.keys()))
        target_hareke = st.radio("İşaretçi Fonksiyonu (Hareke):", ["Üstün", "Esre", "Ötre"])

        harf_meta = st.session_state.db[target_harf]
        base = harf_meta["okunusu"]
        is_kalin = "Kalın" in harf_meta["tip"]

    with col_view:
        visual = ""
        calculated_sound = ""

        if target_hareke == "Üstün":
            visual = f"َ {harf_meta['yalın']}"
            if target_harf == "Elif":
                calculated_sound = "E"
            elif target_harf == "Ra":
                calculated_sound = "RA"
            else:
                calculated_sound = base + "A" if is_kalin else base + "E"

        elif target_hareke == "Esre":
            visual = f"ِ {harf_meta['yalın']}"
            if target_harf == "Elif":
                calculated_sound = "İ"
            else:
                calculated_sound = base + "I" if is_kalin else base + "İ"

        elif target_hareke == "Ötre":
            visual = f"ُ {harf_meta['yalın']}"
            if target_harf == "Elif":
                calculated_sound = "Ü"
            else:
                calculated_sound = base + "U" if is_kalin else base + "Ü"

        st.markdown(f'<div class="arabic-main">{visual}</div>', unsafe_allow_html=True)
        st.metric(label="Derlenmiş Çıktı Sesi", value=calculated_sound)

    st.markdown("---")
    st.subheader("📚 Özel Durum Kontrolleri (Tecvid Koşulları)")

    t1, t2 = st.columns(2)

    with t1:
        st.markdown('<div class="scientific-card">', unsafe_allow_html=True)
        st.markdown("**🔄 Cezm (ْ) Fonksiyonu:**")
        st.code(
            """def cezm(onceki_ses, mevcut_harf):
    # Cezm: Kendinden önceki harekeli harfin sesini tutar
    return onceki_ses + mevcut_harf.sabit_ses""",
            language="python",
        )
        st.caption("📌 Görevi: Ses akışını keser, harfi duraklatır. Örn: El, Ek, Min.")
        st.markdown("</div>", unsafe_allow_html=True)

    with t2:
        st.markdown('<div class="scientific-card">', unsafe_allow_html=True)
        st.markdown("**⚡ Şedde (ّ) Fonksiyonu:**")
        st.code(
            """def sedde(onceki_ses, mevcut_harf, hareke):
    # Şedde: Harfi iki kez okutur
    # İlkinde cezm gibi tutar, ikincisinde harekeyle bırakır
    return onceki_ses + mevcut_harf.sabit_ses + hareke_sesi""",
            language="python",
        )
        st.caption("📌 Görevi: Harfi iki kat okutur, vurgulu hale getirir. Örn: En-Ne, İn-Ne.")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.caption("🔊 Ses motoru | Fonetik dönüşüm | 28 harf + 3 hareke + özel durumlar")

# ==============================================================================
# MODÜL 3: ALGORİTMİK KELİME AYRIŞTIRICI
# ==============================================================================
elif menu == "Modül 3: Algoritmik Kelime Ayrıştırıcı":
    st.header("🧩 Kelime Ayrıştırma ve Tokenize Motoru")
    st.markdown("*Bitişik yazılmış bütünsel bir kelime verisini sağdan sola doğru tarayarak mantıksal hecelere parçalayın.*")

    selected_word = st.selectbox("Çözümlenecek Kelime Örneği:", list(st.session_state.words_dataset.keys()))
    steps = st.session_state.words_dataset[selected_word]

    st.markdown(f'<div class="arabic-main">{selected_word}</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("🔄 Sağdan Sola Sıralı İşlem Adımları")

    full_reading = ""

    for index, step in enumerate(steps):
        full_reading += step["read"]
        st.markdown(
            f"""<div class="step-box">
            <b>Adım {index + 1}:</b> 
            Karakter: <b>{step['char']}</b> | 
            Uygulanan Hareke Filtresi: <b>{step['hareke']}</b> | 
            Çıkan Parça Ses: <b>{step['read']}</b>
            </div>""",
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.success(f"🎯 Derleme Başarılı! Kelimenin Birleşik Fonetik Okunuşu: **{full_reading}**")

    st.markdown("---")
    st.caption("🧩 Tokenize motoru | Sağdan sola analiz | Hareke filtreleme")

# ==============================================================================
# MODÜL 4: İNTERAKTİF DEBUGGER (SINAV)
# ==============================================================================
elif menu == "Modül 4: İnteraktif Debugger (Sınav)":
    st.header("⚡ Derleyici Hata Ayıklama (Zihinsel Test)")
    st.markdown("*Rastgele üretilen harf ve pozisyonları doğru tahmin ederek zihin testi yapın.*")

    if "quiz_harf" not in st.session_state:
        st.session_state.quiz_harf = random.choice(list(st.session_state.db.keys()))
        st.session_state.quiz_pos = random.choice(["yalın", "başta", "ortada", "sonda"])
        st.session_state.reveal = False
        st.session_state.score = 0
        st.session_state.total = 0

    target_data = st.session_state.db[st.session_state.quiz_harf]

    st.markdown("---")
    st.subheader("🔍 Test Edilen Karakter")

    st.markdown(
        f'<div class="arabic-main" style="font-size: 120px !important;">{target_data[st.session_state.quiz_pos]}</div>',
        unsafe_allow_html=True,
    )

    pos_names = {"yalın": "YALIN", "başta": "BAŞTA", "ortada": "ORTADA", "sonda": "SONDA"}
    st.info(f"💡 İpucu: Bu harf kelimenin **{pos_names[st.session_state.quiz_pos]}** halindedir.")

    st.markdown("---")
    
    col_quiz1, col_quiz2, col_quiz3 = st.columns(3)

    with col_quiz1:
        if st.button("▶ Kodu Çalıştır (Cevabı Gör)", use_container_width=True):
            st.session_state.reveal = True
            st.session_state.total += 1

    with col_quiz2:
        if st.button("✅ Doğru Bildim", use_container_width=True):
            if st.session_state.reveal:
                st.session_state.score += 1
                st.session_state.reveal = False
                st.session_state.quiz_harf = random.choice(list(st.session_state.db.keys()))
                st.session_state.quiz_pos = random.choice(["yalın", "başta", "ortada", "sonda"])
                st.rerun()
            else:
                st.warning("⚠️ Önce cevabı görün!")

    with col_quiz3:
        if st.button("🔄 Sonraki Soru", use_container_width=True):
            st.session_state.quiz_harf = random.choice(list(st.session_state.db.keys()))
            st.session_state.quiz_pos = random.choice(["yalın", "başta", "ortada", "sonda"])
            st.session_state.reveal = False
            st.rerun()

    if st.session_state.reveal:
        st.markdown("---")
        st.subheader("📊 Debug Sonuçları")

        col_res1, col_res2 = st.columns(2)

        with col_res1:
            st.warning(f"💡 Çözümleme Sonucu: Bu harf **{st.session_state.quiz_harf}** harfidir.")
            st.markdown(
                f'<div class="scientific-card">📌 <b>Karakter Tipi / Sınıfı:</b> {target_data["tip"]}</div>',
                unsafe_allow_html=True,
            )

        with col_res2:
            st.markdown(
                f'<div class="scientific-card">🔗 <b>Bitişme Durumu:</b> {"Aktif (Bağlanabilir)" if target_data["bitisir"] else "Pasif (Kesici)"}</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="scientific-card">📖 <b>Tanım:</b> {target_data["tanım"]}</div>',
                unsafe_allow_html=True,
            )

    st.markdown("---")
    st.subheader("📊 Skor Tablosu")
    col_score1, col_score2 = st.columns(2)
    with col_score1:
        st.metric("✅ Doğru", st.session_state.score)
    with col_score2:
        st.metric("📝 Toplam", st.session_state.total)

    st.markdown("---")
    st.caption("⚡ Debugger | Rastgele test | 28 harf + 4 pozisyon | Zihinsel pratik")

# ==============================================================================
# MODÜL 5: İLERLEME LOGU VE İSTATİSTİKLER
# ==============================================================================
elif menu == "Modül 5: İlerleme Logu ve İstatistikler":
    st.header("📊 8 Haftalık Çalışma Takip Matrisi")
    st.markdown("*Haftalık gelişim durumunuzu loglayın ve sistemi optimize edin.*")

    weeks = [
        ("Hafta 1", "Harf Kütüphanesinin Belleğe Yüklenmesi (28 Harf Yalın Hali)"),
        ("Hafta 2", "Pozisyon Kontrolü (Başta, Ortada, Sonda Yazılış Formları)"),
        ("Hafta 3", "Temel Ses Motorunun Aktif Edilmesi (Üstün, Esre, Ötre Kuralları)"),
        ("Hafta 4", "Mekanik Bağlantı Entegrasyonu (Cezm ve Şedde Kurallarının Çalıştırılması)"),
        ("Hafta 5", "Süre Uzatma Algoritması (Med Harfleri ve Tenvin Yapıları)"),
        ("Hafta 6", "Gelişmiş Ses Filtreleri (Büyük Uzatmalar ve Allah Kuralları)"),
        ("Hafta 7", "Satır Tarama Döngüsü (Tam Ayet Geçişleri ve Durak Algoritmaları)"),
        ("Hafta 8", "Canlı Üretim ve Kararlılık Testi (Kısa Surelerin Akıcı Okunması)"),
    ]

    st.markdown("---")
    st.subheader("📋 Haftalık İlerleme Logu")

    done_count = 0

    for w_id, desc in weeks:
        if st.checkbox(f"**{w_id}** - {desc}"):
            done_count += 1

    progress = done_count / len(weeks)

    st.markdown("---")
    st.subheader("📈 Genel Proje İlerleme Durumu")

    col_p1, col_p2, col_p3 = st.columns(3)

    with col_p1:
        st.progress(progress)
        st.caption(f"İlerleme: %{int(progress * 100)}")

    with col_p2:
        st.metric(label="Tamamlanan Hafta", value=f"{done_count}/{len(weeks)}")

    with col_p3:
        remaining = len(weeks) - done_count
        status = "✅ Tamamlandı" if progress == 1.0 else f"⏳ Kalan: {remaining} hafta"
        st.metric(label="Durum", value=status)

    if progress == 1.0:
        st.balloons()
        st.success("🎉 Tebrikler! 8 haftalık programı başarıyla tamamladınız!")

    st.markdown("---")
    st.caption("📊 İlerleme takip | 8 haftalık müfredat | Otomatik hesaplama")

# ==============================================================================
# MODÜL 6: FLASH CARD SİSTEMİ
# ==============================================================================
elif menu == "🃏 Modül 6: Flash Card Sistemi":
    st.header("🃏 İnteraktif Flash Card Sistemi")
    st.markdown("*Görsel hafıza tekniği ile Arapça harfleri ve okunuşlarını öğrenin.*")

    if "flip_state" not in st.session_state:
        st.session_state.flip_state = False
    if "slide_idx" not in st.session_state:
        st.session_state.slide_idx = 0
    if "flash_mode" not in st.session_state:
        st.session_state.flash_mode = "Tek Kart"

    flash_mode = st.radio(
        "Görüntüleme Modu:",
        ["Tek Kart", "Grid Görünüm", "Çevrilebilir Kart", "Slayt Gösterisi"],
        horizontal=True,
        key="flash_mode_radio"
    )
    st.session_state.flash_mode = flash_mode

    if flash_mode == "Tek Kart":
        selected = st.selectbox("Harf Seç:", list(st.session_state.db.keys()))
        data = st.session_state.db[selected]
        
        hareke_sec = st.selectbox("Hareke:", ["Yok", "Üstün (َ)", "Esre (ِ)", "Ötre (ُ)"])
        
        harf_arapca = data['yalın']
        hareke_sim = ""
        okunus = data['okunusu']
        
        if "Üstün" in hareke_sec:
            hareke_sim = "َ"
            okunus += "E"
        elif "Esre" in hareke_sec:
            hareke_sim = "ِ"
            okunus += "İ"
        elif "Ötre" in hareke_sec:
            hareke_sim = "ُ"
            okunus += "U"
        
        st.markdown(f"""
        <div class="flash-card">
            <div class="number">#{list(st.session_state.db.keys()).index(selected) + 1}</div>
            <div class="tip-badge">{data['tip']}</div>
            <div class="hareke-display" style="top: 50%; left: 10%;">{hareke_sim}</div>
            <div class="hareke-display" style="bottom: 30%; right: 10%; font-size: 30px;">{hareke_sim}</div>
            <div class="arabic">{hareke_sim}{harf_arapca}</div>
            <div class="okunus">{okunus}</div>
            <div class="info">
                <span>🔗 {'Bağlanır' if data['bitisir'] else 'Kesici'}</span>
                <span>📖 {data['tanım'][:30]}</span>
                <span>📍 {data.get('cikis_noktasi', '')}</span>
            </div>
            <div class="glow-line"></div>
        </div>
        """, unsafe_allow_html=True)

    elif flash_mode == "Grid Görünüm":
        st.subheader("📚 28 Harf Grid Görünümü")
        cols = st.columns(4)
        for idx, (name, data) in enumerate(st.session_state.db.items()):
            col = cols[idx % 4]
            with col:
                st.markdown(f"""
                <div class="grid-card">
                    <div style="
                        font-size: 56px;
                        font-family: 'Amiri', 'Traditional Arabic', 'Scheherazade New', serif;
                        color: #e0e0e0;
                        direction: rtl;
                        text-shadow: 0 0 20px rgba(0,212,255,0.1);
                    ">{data['yalın']}</div>
                    <div style="
                        font-size: 14px;
                        color: #00d4ff;
                        margin-top: 8px;
                        font-weight: 600;
                        letter-spacing: 1px;
                    ">{name}</div>
                    <div style="
                        font-size: 13px;
                        color: #666688;
                        margin-top: 4px;
                    ">/ {data['okunusu']} /</div>
                    <div style="
                        font-size: 10px;
                        color: #444466;
                        margin-top: 4px;
                        border-top: 1px solid rgba(0,212,255,0.05);
                        padding-top: 4px;
                    ">{data['tip']}</div>
                </div>
                """, unsafe_allow_html=True)

    elif flash_mode == "Çevrilebilir Kart":
        st.subheader("🔄 Çevrilebilir Kart")
        
        col_flip1, col_flip2 = st.columns([1, 3])
        with col_flip1:
            if st.button("🔄 Çevir", use_container_width=True):
                st.session_state.flip_state = not st.session_state.flip_state
        
        selected = st.selectbox("Harf:", list(st.session_state.db.keys()), key="flip_select")
        data = st.session_state.db[selected]
        
        if not st.session_state.flip_state:
            st.markdown(f"""
            <div class="flip-container">
                <div class="flip-inner">
                    <div class="flip-front">
                        <div style="
                            font-size: 130px;
                            font-family: 'Amiri', 'Traditional Arabic', 'Scheherazade New', serif;
                            color: #e0e0e0;
                            direction: rtl;
                            text-shadow: 0 0 40px rgba(0,212,255,0.2);
                        ">{data['yalın']}</div>
                        <div style="
                            font-size: 16px;
                            color: #666688;
                            margin-top: 20px;
                        ">👆 Kartı çevirmek için butona tıklayın</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="flip-container">
                <div class="flip-inner flipped">
                    <div class="flip-back">
                        <div style="
                            font-size: 80px;
                            font-weight: 700;
                            background: linear-gradient(135deg, #00d4ff, #7b2ffc);
                            -webkit-background-clip: text;
                            -webkit-text-fill-color: transparent;
                            background-clip: text;
                        ">{data['okunusu']}</div>
                        <div style="
                            font-size: 20px;
                            color: #8888aa;
                            margin-top: 10px;
                            font-weight: 600;
                        ">{selected}</div>
                        <div style="
                            font-size: 16px;
                            color: #666688;
                            margin-top: 5px;
                        ">📌 {data['tip']}</div>
                        <div style="
                            font-size: 14px;
                            color: #8888aa;
                            max-width: 400px;
                            line-height: 1.8;
                            margin-top: 15px;
                            text-align: center;
                            padding: 0 20px;
                        ">{data['tanım']}</div>
                        <div style="
                            margin-top: 20px;
                            display: flex;
                            gap: 10px;
                            justify-content: center;
                            flex-wrap: wrap;
                        ">
                            <span style="
                                background: rgba(0,212,255,0.1);
                                padding: 5px 15px;
                                border-radius: 20px;
                                font-size: 12px;
                                color: #00d4ff;
                                border: 1px solid rgba(0,212,255,0.2);
                            ">{'✅ Bağlanır' if data['bitisir'] else '❌ Kesici'}</span>
                            <span style="
                                background: rgba(123,47,252,0.1);
                                padding: 5px 15px;
                                border-radius: 20px;
                                font-size: 12px;
                                color: #7b2ffc;
                                border: 1px solid rgba(123,47,252,0.2);
                            ">{data.get('cikis_noktasi', '')}</span>
                            <span style="
                                background: rgba(255,107,107,0.1);
                                padding: 5px 15px;
                                border-radius: 20px;
                                font-size: 12px;
                                color: #ff6b6b;
                                border: 1px solid rgba(255,107,107,0.2);
                            ">{data.get('sifat', '')}</span>
                        </div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    elif flash_mode == "Slayt Gösterisi":
        st.subheader("🎯 Slayt Gösterisi")
        
        letters = list(st.session_state.db.keys())
        total = len(letters)
        
        col_prev, col_center, col_next = st.columns([1, 3, 1])
        
        with col_prev:
            if st.button("◀", use_container_width=True):
                st.session_state.slide_idx = (st.session_state.slide_idx - 1) % total
        
        with col_center:
            st.session_state.slide_idx = st.slider("", 0, total-1, st.session_state.slide_idx, key="slide_slider")
        
        with col_next:
            if st.button("▶", use_container_width=True):
                st.session_state.slide_idx = (st.session_state.slide_idx + 1) % total
        
        current = letters[st.session_state.slide_idx]
        data = st.session_state.db[current]
        
        st.markdown(f"""
        <div class="slide-card">
            <div style="
                background: linear-gradient(145deg, #1a1a2e, #0f0f1f);
                border-radius: 20px;
                padding: 50px 20px;
                text-align: center;
                border: 2px solid rgba(0,212,255,0.15);
                position: relative;
                overflow: hidden;
                min-height: 350px;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
            ">
                <div class="rotate-bg" style="
                    position: absolute;
                    top: -50%; left: -50%;
                    width: 200%; height: 200%;
                    background: radial-gradient(circle, 
                                rgba(0,212,255,0.02) 0%, 
                                transparent 70%);
                "></div>
                <div style="
                    font-size: 130px;
                    font-family: 'Amiri', 'Traditional Arabic', 'Scheherazade New', serif;
                    color: #e0e0e0;
                    direction: rtl;
                    position: relative;
                    z-index: 1;
                    text-shadow: 0 0 40px rgba(0,212,255,0.15);
                ">{data['yalın']}</div>
                <div style="
                    font-size: 28px;
                    font-weight: 600;
                    color: #00d4ff;
                    position: relative;
                    z-index: 1;
                    letter-spacing: 2px;
                    margin-top: 10px;
                    text-shadow: 0 0 20px rgba(0,212,255,0.2);
                ">{current}</div>
                <div style="
                    font-size: 20px;
                    color: #666688;
                    position: relative;
                    z-index: 1;
                    margin-top: 5px;
                ">/ {data['okunusu']} /</div>
                <div style="
                    font-size: 14px;
                    color: #444466;
                    position: relative;
                    z-index: 1;
                    margin-top: 10px;
                ">{data['tip']} | {data.get('cikis_noktasi', '')}</div>
                <div style="
                    position: absolute;
                    bottom: 0; left: 0;
                    width: 100%; height: 3px;
                    background: linear-gradient(90deg, 
                                #00d4ff, #7b2ffc, #ff6b6b);
                    z-index: 1;
                    animation: glowMove 2s linear infinite;
                    background-size: 200% 100%;
                "></div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.progress((st.session_state.slide_idx + 1) / total)
        st.caption(f"📌 {st.session_state.slide_idx + 1} / {total} - {data['tanım'][:50]}...")

    st.markdown("---")
    st.caption("🃏 Flash Card sistemi | Görsel hafıza | 28 harf | 4 görüntüleme modu")

# ==============================================================================
# MODÜL 7: SESLİ FLASH CARD SİSTEMİ (3'LÜ HİBRİT)
# ==============================================================================
elif menu == "🎵 Modül 7: Sesli Flash Card Sistemi":
    st.header("🎵 Sesli Flash Card Sistemi")
    st.markdown("*3 farklı ses motoru ile görsel ve işitsel hafıza geliştirin.*")
    
    # ElevenLabs API Key (isteğe bağlı)
    with st.expander("⚙️ ElevenLabs API Ayarları (Premium)"):
        api_key = st.text_input("ElevenLabs API Key:", type="password")
        if api_key:
            st.session_state.elevenlabs_api_key = api_key
            st.success("✅ API Key kaydedildi!")
    
    # Ses motoru seçimi
    ses_modu = st.radio(
        "Ses Motoru Modu:",
        ["🔊 Hibrit (3 Motor Birden)", "🎵 Google TTS", "🌐 Tarayıcı TTS", "🎧 ElevenLabs"],
        horizontal=True
    )
    
    # Harf seçimi
    st.subheader("📖 Harf Seçimi")
    col_harf1, col_harf2 = st.columns(2)
    
    with col_harf1:
        selected = st.selectbox("Harf Seç:", list(st.session_state.db.keys()))
    
    with col_harf2:
        hareke_sec = st.selectbox("Hareke:", ["Yok", "Üstün (َ)", "Esre (ِ)", "Ötre (ُ)", "Cezm (ْ)", "Şedde (ّ)"])
    
    data = st.session_state.db[selected]
    
    # Harf ve hareke kombinasyonu
    hareke_map = {
        'Yok': ('', ''),
        'Üstün (َ)': ('َ', 'E'),
        'Esre (ِ)': ('ِ', 'İ'),
        'Ötre (ُ)': ('ُ', 'U'),
        'Cezm (ْ)': ('ْ', ''),
        'Şedde (ّ)': ('ّ', '')
    }
    
    hareke_sim, hareke_ses = hareke_map.get(hareke_sec, ('', ''))
    arapca_metin = hareke_sim + data['yalın']
    okunus = data['okunusu'] + hareke_ses if hareke_ses else data['okunusu']
    
    # Kart gösterimi
    st.markdown(f"""
    <div class="flash-card" style="max-width: 500px; margin: 20px auto;">
        <div class="number">#{list(st.session_state.db.keys()).index(selected) + 1}</div>
        <div class="tip-badge">{data['tip']}</div>
        <div class="arabic">{arapca_metin}</div>
        <div class="okunus">{okunus}</div>
        <div class="info">
            <span>🔗 {'Bağlanır' if data['bitisir'] else 'Kesici'}</span>
            <span>📍 {data.get('cikis_noktasi', '')}</span>
            <span>🏷️ {data.get('sifat', '')}</span>
        </div>
        <div class="glow-line"></div>
    </div>
    """, unsafe_allow_html=True)
    
    # Ses kontrolleri
    st.markdown("---")
    st.subheader("🔊 Ses Kontrolleri")
    
    col_ses1, col_ses2, col_ses3 = st.columns(3)
    
    with col_ses1:
        if st.button("🇸🇦 Arapça Oku", use_container_width=True):
            if ses_modu == "🔊 Hibrit (3 Motor Birden)":
                st.markdown(ses_olustur_hibrit(arapca_metin, lang='ar'), unsafe_allow_html=True)
            elif ses_modu == "🎵 Google TTS":
                st.markdown(ses_olustur_tek(arapca_metin, motor='google', lang='ar'), unsafe_allow_html=True)
            elif ses_modu == "🌐 Tarayıcı TTS":
                st.markdown(ses_olustur_tek(arapca_metin, motor='browser', lang='ar'), unsafe_allow_html=True)
            else:
                # ElevenLabs
                if st.session_state.get("elevenlabs_api_key", ""):
                    try:
                        import requests
                        api_key = st.session_state.elevenlabs_api_key
                        url = "https://api.elevenlabs.io/v1/text-to-speech/21m00Tcm4TlvDq8ikWAM"
                        headers = {"xi-api-key": api_key, "Content-Type": "application/json"}
                        data_req = {"text": arapca_metin, "model_id": "eleven_monolingual_v1"}
                        response = requests.post(url, json=data_req, headers=headers)
                        if response.status_code == 200:
                            audio_base64 = base64.b64encode(response.content).decode()
                            st.markdown(f"""
                            <audio controls autoplay style="width: 100%;">
                                <source src="data:audio/mpeg;base64,{audio_base64}" type="audio/mpeg">
                            </audio>
                            """, unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"ElevenLabs hatası: {str(e)}")
                else:
                    st.warning("⚠️ ElevenLabs API Key gerekli!")
    
    with col_ses2:
        if st.button("🇹🇷 Türkçe Okunuş", use_container_width=True):
            if ses_modu == "🔊 Hibrit (3 Motor Birden)":
                st.markdown(ses_olustur_hibrit(okunus, lang='tr'), unsafe_allow_html=True)
            elif ses_modu == "🎵 Google TTS":
                st.markdown(ses_olustur_tek(okunus, motor='google', lang='tr'), unsafe_allow_html=True)
            elif ses_modu == "🌐 Tarayıcı TTS":
                st.markdown(ses_olustur_tek(okunus, motor='browser', lang='tr'), unsafe_allow_html=True)
            else:
                st.warning("ElevenLabs Türkçe desteklemiyor")
    
    with col_ses3:
        if st.button("⏹️ Durdur", use_container_width=True):
            st.components.v1.html("""
            <script>
            window.speechSynthesis.cancel();
            </script>
            """, height=0)
            st.info("🔇 Ses durduruldu")
    
    # Otomatik okuma
    st.markdown("---")
    st.subheader("⚙️ Otomatik Okuma")
    
    col_auto1, col_auto2 = st.columns([2, 1])
    
    with col_auto1:
        auto_read = st.checkbox("🔄 Otomatik Okuma (Harf değiştiğinde seslendir)")
    
    with col_auto2:
        if auto_read:
            if st.button("🔊 Şimdi Oku", use_container_width=True):
                st.markdown(ses_olustur_tek(arapca_metin, motor='browser', lang='ar'), unsafe_allow_html=True)
    
    # Ses ayarları
    st.markdown("---")
    st.subheader("🎛️ Ses Ayarları")
    
    col_ayar1, col_ayar2, col_ayar3 = st.columns(3)
    
    with col_ayar1:
        hiz = st.slider("Konuşma Hızı", 0.5, 2.0, 0.9, 0.1)
    
    with col_ayar2:
        perde = st.slider("Perde", 0.5, 1.5, 1.0, 0.1)
    
    with col_ayar3:
        ses_yuksekligi = st.slider("Ses Seviyesi", 0.0, 1.0, 1.0, 0.1)
    
    # Otomatik okuma JS
    if auto_read:
        escaped_text = arapca_metin.replace("'", "\\'").replace('"', '\\"')
        st.components.v1.html(f"""
        <script>
        // Otomatik okuma için session değişkeni
        if (!window.autoReadInterval) {{
            window.autoReadInterval = setInterval(function() {{
                var utterance = new SpeechSynthesisUtterance('{escaped_text}');
                utterance.lang = 'ar-SA';
                utterance.rate = {hiz};
                utterance.pitch = {perde};
                utterance.volume = {ses_yuksekligi};
                window.speechSynthesis.speak(utterance);
            }}, 3000);
        }}
        </script>
        """, height=0)
    else:
        st.components.v1.html("""
        <script>
        if (window.autoReadInterval) {
            clearInterval(window.autoReadInterval);
            window.autoReadInterval = null;
        }
        </script>
        """, height=0)
    
    # Bilgi
    st.markdown("---")
    st.info("""
    💡 **Ses Motorları Hakkında:**
    - **Google TTS**: En kaliteli Arapça ses, internet gerekli
    - **Tarayıcı TTS**: İnternetsiz çalışır, tüm tarayıcılarda desteklenir
    - **ElevenLabs**: En gerçekçi ses, API key gerekli
    - **Hibrit Mod**: 3 motor birden dener, en iyisini sunar
    """)
    
    st.caption("🎵 Sesli Flash Card | 3'lü Hibrit Ses Sistemi | 28 Harf")

# ==============================================================================
# FOOTER
# ==============================================================================
st.markdown("---")
st.markdown(
    """<div style="text-align: center; color: #444466; padding: 20px; border-top: 1px solid rgba(0,212,255,0.05); margin-top: 20px;">
    🤖 <b>Algoritmik Kur'an İşletim Sistemi v2.0</b><br>
    <span style="font-size: 12px;">Ahmet ALTINOK tarafından geliştirilmektedir. | Haziran 2026</span><br>
    <span style="font-size: 11px; color: #333355;">Resmi müfredat ve ses desteği için Diyanet portalları referans alınmalıdır.</span>
    </div>""",
    unsafe_allow_html=True,
)
