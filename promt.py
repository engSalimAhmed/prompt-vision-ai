import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. إعدادات المنصة الرسمية
st.set_page_config(
    page_title="Salim Ahmed Bayashot | Prompt Vision AI", 
    page_icon="🪄", 
    layout="centered"
)

# 2. تصميم الواجهة الاحترافية (CSS)
st.markdown("""
    <style>
    .stApp { background-color: #FAFAFA; }
    h1, h2, h3 { color: #4A148C !important; font-family: 'Segoe UI', sans-serif; }
    
    .stTabs [data-baseweb="tab"] { color: #7E57C2; font-weight: 600; font-size: 16px; }
    .stTabs [aria-selected="true"] { border-bottom: 2px solid #7E57C2 !important; }

    .stButton>button {
        background-color: #7E57C2; color: white;
        border-radius: 6px; border: none;
        padding: 10px 24px; transition: 0.3s;
        width: 100%; font-weight: 600;
    }
    .stButton>button:hover { background-color: #5E35B1; box-shadow: 0 4px 12px rgba(126, 87, 194, 0.3); }

    .prompt-card {
        background: white; border: 1px solid #E1BEE7;
        border-radius: 12px; padding: 15px; margin-bottom: 15px;
    }
    .prompt-card h4 { color: #6A1B9A !important; margin: 0; }

    .process-box {
        background: #F3E5F5; border-radius: 12px;
        padding: 20px; margin: 15px 0; border: 1px solid #D1C4E9;
    }

    .footer {
        position: fixed; bottom: 0; left: 0; width: 100%;
        background-color: #FFFFFF; text-align: center;
        padding: 12px; border-top: 1px solid #EEEEEE; z-index: 100;
    }
    .footer p { color: #616161 !important; margin: 0 0 8px 0; font-size: 14px; }
    .social-link {
        display: inline-flex; align-items: center; gap: 8px;
        margin: 0 10px; text-decoration: none; font-weight: 600;
        padding: 6px 16px; border-radius: 25px; color: white !important;
        font-size: 14px; transition: 0.3s;
    }
    .insta-link { background: linear-gradient(45deg, #f09433, #e6683c, #dc2743, #cc2366, #bc1888); }
    .whatsapp-link { background-color: #25D366; }
    .social-link:hover { transform: translateY(-2px); opacity: 0.9; }
    .padding-bottom { padding-bottom: 120px; }
    </style>
""", unsafe_allow_html=True)

# 3. إعداد نموذج الذكاء الاصطناعي (تحديث طريقة جلب الـ API)
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
except Exception:
    API_KEY = "AIzaSyD0cQLXs9N_1csqwCytabCSXfl3-BosJo4"

genai.configure(api_key=API_KEY)

@st.cache_resource
def load_model():
    for model_id, label in [
        ('models/gemini-2.0-flash', 'Gemini 2.0 Flash'),
        ('models/gemini-1.5-flash', 'Gemini 1.5 Flash'),
    ]:
        try:
            m = genai.GenerativeModel(model_id)
            return m, label
        except Exception: continue
    return None, None

model, model_name = load_model()

# ===================== محتوى المنصة =====================
st.markdown("<div class='padding-bottom'>", unsafe_allow_html=True)
st.title("Prompt Vision AI 🪄")
st.caption(f"نظام معالجة الصور المعتمد على تقنيات {model_name}" if model_name else "جاري تهيئة النظام...")

t1, t2, t3 = st.tabs(["تحليل الصور", "المعالجة الذكية", "المكتبة المرجعية"])

# --- التبويب 1: التحليل التلقائي ---
with t1:
    st.write("يرجى تحميل الصورة ليقوم النظام بتحليلها تلقائياً واستخراج الوصف الأمثل.")
    file = st.file_uploader("تحميل ملف الصورة (JPG/PNG)", type=["jpg", "png", "jpeg"], key="main_up")
    if file:
        img = Image.open(file)
        st.image(img, use_container_width=True)
        if st.button("🚀 بدء التحليل الشامل"):
            with st.spinner("يتم الآن تحليل البيانات البصرية..."):
                try:
                    instruction = "Analyze this image and write a detailed professional Midjourney prompt. Return only the prompt in English."
                    res = model.generate_content([instruction, img])
                    st.success("اكتملت المعالجة")
                    st.text_area("الأمر الناتج (Prompt):", value=res.text, height=200)
                except Exception as e: st.error(f"خطأ: {e}")

# --- التبويب 2: إزالة العناصر ---
with t2:
    st.markdown("### إزالة العناصر وإعادة التكوين")
    file_rm = st.file_uploader("تحميل الصورة للمعالجة", type=["jpg", "png", "jpeg"], key="rm_up")
    if file_rm:
        st.image(Image.open(file_rm), use_container_width=True)
        st.markdown("<div class='process-box'>", unsafe_allow_html=True)
        target = st.text_input("تحديد العناصر المراد إزالتها:", placeholder="مثال: الأشخاص، العيوب، الخلفية")
        if st.button("توليد أمر المعالجة"):
            if target:
                with st.spinner("جاري صياغة الأمر..."):
                    p = f"Generate an inpainting prompt to remove [{target}]. Maintain background consistency."
                    res = model.generate_content([p, Image.open(file_rm)])
                    st.text_area("أمر المعالجة المستخرج:", value=res.text, height=200)
            else: st.warning("يرجى إدخال وصف العناصر")

# --- التبويب 3: المكتبة ---
with t3:
    st.markdown("### مكتبة الأوامر القياسية")
    prompts_db = {
        "تحسين الجودة (8K)": "Ultra-high resolution 8K photorealistic prompt, intricate details...",
        "الهوية البصرية (Logo)": "Minimalist professional logo design, vector style...",
        "التصوير السينمائي (Portrait)": "Cinematic portrait photography, 85mm lens, dramatic lighting..."
    }
    for title, p_text in prompts_db.items():
        with st.expander(title):
            st.code(p_text, language='text')

st.markdown("</div>", unsafe_allow_html=True)

# 5. الفوتر الرسمي (باسم سالم بايعشوت)
st.markdown(f"""
    <div class="footer">
        <p>Developed by <b>Salim Ahmed Bayashot</b></p>
        <div>
            <a href="https://instagram.com/Thedevil.9" target="_blank" class="social-link insta-link">Instagram</a>
            <a href="https://wa.me/967776923392" target="_blank" class="social-link whatsapp-link">WhatsApp</a>
        </div>
    </div>
""", unsafe_allow_html=True)

