import streamlit as st
import json
import os
import hashlib
from datetime import datetime
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client
try:
    groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
except Exception as e:
    groq_client = None

# File paths for JSON storage
USERS_FILE = "users.json"
CONTENT_HISTORY_FILE = "content_history.json"

# ==================== UTILITY FUNCTIONS ====================

def load_json_file(filepath):
    """Load data from JSON file"""
    if os.path.exists(filepath):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_json_file(filepath, data):
    """Save data to JSON file"""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except:
        return False

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def init_session_state():
    """Initialize session state variables"""
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'username' not in st.session_state:
        st.session_state.username = None
    if 'page' not in st.session_state:
        st.session_state.page = 'home'

# ==================== AUTHENTICATION FUNCTIONS ====================

def signup_user(username, email, password):
    """Register a new user"""
    users = load_json_file(USERS_FILE)
    
    if username in users:
        return False, "Username already exists"
    
    users[username] = {
        "email": email,
        "password": hash_password(password),
        "created_at": datetime.now().isoformat()
    }
    
    if save_json_file(USERS_FILE, users):
        return True, "Account created successfully!"
    return False, "Error creating account"

def login_user(username, password):
    """Authenticate user"""
    users = load_json_file(USERS_FILE)
    
    if username not in users:
        return False, "Username not found"
    
    if users[username]["password"] == hash_password(password):
        st.session_state.logged_in = True
        st.session_state.username = username
        st.session_state.page = 'generator'
        return True, "Login successful!"
    
    return False, "Incorrect password"

def logout_user():
    """Logout current user"""
    st.session_state.logged_in = False
    st.session_state.username = None
    st.session_state.page = 'home'

# ==================== CONTENT GENERATION ====================

def generate_content(topic, platform, language):
    """Generate platform-specific content using Groq API"""
    if not groq_client:
        return "⚠️ Groq API key not configured. Please add your API key to the .env file."
    
    # Platform-specific prompts
    prompts = {
        "Instagram": f"""Create an engaging Instagram post about "{topic}" in {language}.
Include:
- A captivating caption with emojis
- 20-30 relevant hashtags
- A call-to-action
Keep it visually appealing and shareable.""",
        
        "Twitter": f"""Create a Twitter/X thread about "{topic}" in {language}.
Include:
- 3-5 connected tweets
- Each tweet under 280 characters
- Relevant hashtags
- Engaging and concise tone""",
        
        "WhatsApp": f"""Create a WhatsApp message about "{topic}" in {language}.
Include:
- Conversational and friendly tone
- Emojis for engagement
- Easy to read and share
- Keep it concise but informative""",
        
        "LinkedIn": f"""Create a professional LinkedIn post about "{topic}" in {language}.
Include:
- Professional and insightful tone
- Industry-relevant insights
- Thought leadership angle
- Engagement question at the end""",
        
        "Facebook": f"""Create an engaging Facebook post about "{topic}" in {language}.
Include:
- Storytelling narrative
- Community-focused approach
- Emojis and engaging format
- Shareable and relatable content"""
    }
    
    try:
        response = groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert social media content creator who creates engaging, platform-specific content."},
                {"role": "user", "content": prompts.get(platform, prompts["Instagram"])}
            ],
            temperature=0.7,
            max_tokens=1024
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return f"⚠️ Error generating content: {str(e)}"

def save_to_history(username, topic, platform, language, content):
    """Save generated content to history"""
    history = load_json_file(CONTENT_HISTORY_FILE)
    
    if username not in history:
        history[username] = []
    
    history[username].append({
        "topic": topic,
        "platform": platform,
        "language": language,
        "content": content,
        "timestamp": datetime.now().isoformat()
    })
    
    save_json_file(CONTENT_HISTORY_FILE, history)

def get_user_history(username):
    """Get user's content history"""
    history = load_json_file(CONTENT_HISTORY_FILE)
    return history.get(username, [])

# ==================== CUSTOM CSS ====================

def load_custom_css():
    """Load custom CSS for aesthetic design"""
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;600;700;800&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0f0f0f 0%, #1a0b2e 50%, #0f0f0f 100%);
        color: #ffffff;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom Header */
    .main-header {
        background: linear-gradient(135deg, #6b2d5c 0%, #1a0b2e 100%);
        padding: 1.5rem 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(107, 45, 92, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .main-header h1 {
        margin: 0;
        background: linear-gradient(135deg, #00d4aa 0%, #ffffff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.5rem;
        font-weight: 800;
    }
    
    /* Hero Section */
    .hero-section {
        text-align: center;
        padding: 4rem 2rem;
        background: linear-gradient(135deg, rgba(107, 45, 92, 0.2) 0%, rgba(26, 11, 46, 0.2) 100%);
        border-radius: 20px;
        margin: 2rem 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .hero-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #00d4aa 0%, #6b2d5c 50%, #00d4aa 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
        animation: gradient 3s ease infinite;
        background-size: 200% 200%;
    }
    
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .hero-subtitle {
        font-size: 1.3rem;
        color: #b8b8b8;
        margin-bottom: 2rem;
        line-height: 1.6;
    }
    
    /* Feature Cards */
    .feature-card {
        background: linear-gradient(135deg, rgba(107, 45, 92, 0.15) 0%, rgba(26, 11, 46, 0.15) 100%);
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        border: 1px solid rgba(0, 212, 170, 0.2);
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0, 212, 170, 0.3);
        border-color: rgba(0, 212, 170, 0.5);
    }
    
    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }
    
    .feature-title {
        font-size: 1.5rem;
        font-weight: 600;
        color: #00d4aa;
        margin-bottom: 0.5rem;
    }
    
    .feature-desc {
        color: #b8b8b8;
        line-height: 1.6;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #00d4aa 0%, #6b2d5c 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 10px;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 212, 170, 0.3);
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 25px rgba(0, 212, 170, 0.5);
    }
    
    /* Input Fields */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > select {
        background: rgba(26, 11, 46, 0.5);
        border: 1px solid rgba(0, 212, 170, 0.3);
        border-radius: 10px;
        color: white;
        padding: 0.75rem;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus,
    .stSelectbox > div > div > select:focus {
        border-color: #00d4aa;
        box-shadow: 0 0 20px rgba(0, 212, 170, 0.3);
    }
    
    /* Content Cards */
    .content-card {
        background: linear-gradient(135deg, rgba(107, 45, 92, 0.2) 0%, rgba(26, 11, 46, 0.3) 100%);
        padding: 2rem;
        border-radius: 15px;
        margin: 1.5rem 0;
        border: 1px solid rgba(0, 212, 170, 0.3);
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    
    .platform-badge {
        display: inline-block;
        background: linear-gradient(135deg, #00d4aa 0%, #6b2d5c 100%);
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.9rem;
        margin-bottom: 1rem;
    }
    
    .content-text {
        background: rgba(0, 0, 0, 0.3);
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #00d4aa;
        margin: 1rem 0;
        line-height: 1.8;
        white-space: pre-wrap;
    }
    
    /* Success/Error Messages */
    .stSuccess, .stError, .stWarning, .stInfo {
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: linear-gradient(180deg, #1a0b2e 0%, #0f0f0f 100%);
    }
    
    /* Navigation */
    .nav-link {
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 10px;
        background: rgba(107, 45, 92, 0.2);
        border: 1px solid rgba(0, 212, 170, 0.2);
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .nav-link:hover {
        background: rgba(0, 212, 170, 0.2);
        border-color: #00d4aa;
        transform: translateX(5px);
    }
    
    /* Loading Animation */
    .stSpinner > div {
        border-top-color: #00d4aa !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(107, 45, 92, 0.2);
        border-radius: 10px;
        padding: 0.75rem 1.5rem;
        color: white;
        border: 1px solid rgba(0, 212, 170, 0.2);
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #00d4aa 0%, #6b2d5c 100%);
        border-color: #00d4aa;
    }
    
    /* Divider */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, #00d4aa, transparent);
        margin: 2rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

# ==================== PAGE COMPONENTS ====================

def show_home_page():
    """Display home page"""
    st.markdown("""
    <div class="hero-section">
        <h1 class="hero-title">✨ ContentCraft AI ✨</h1>
        <p class="hero-subtitle">
            Transform your ideas into engaging social media content across multiple platforms with the power of AI
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Features Section
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🤖</div>
            <div class="feature-title">AI-Powered</div>
            <div class="feature-desc">
                Leveraging Groq's Llama 3.3 70B for intelligent, context-aware content generation
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🌍</div>
            <div class="feature-title">Multi-Language</div>
            <div class="feature-desc">
                Create content in 7+ languages to reach global audiences effortlessly
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📱</div>
            <div class="feature-title">Multi-Platform</div>
            <div class="feature-desc">
                Optimized content for Instagram, Twitter, WhatsApp, LinkedIn, and Facebook
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # About Section
    st.markdown("""
    <div class="content-card">
        <h2 style="color: #00d4aa; margin-bottom: 1rem;">📖 About ContentCraft AI</h2>
        <p style="line-height: 1.8; color: #b8b8b8;">
            ContentCraft AI is your ultimate companion for social media content creation. 
            Whether you're a marketer, influencer, or business owner, our AI-powered platform 
            helps you create engaging, platform-specific content in seconds.
        </p>
        <br>
        <p style="line-height: 1.8; color: #b8b8b8;">
            Simply provide a topic, select your target platform and language, and let our 
            advanced AI generate professional-quality content tailored to your needs. Save time, 
            maintain consistency, and boost engagement across all your social media channels.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # CTA Buttons
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        if st.button("🚀 Get Started - Sign Up", use_container_width=True):
            st.session_state.page = 'signup'
            st.rerun()
    
    with col2:
        if st.button("🔑 Login to Your Account", use_container_width=True):
            st.session_state.page = 'login'
            st.rerun()
    
    with col3:
        st.markdown("<div style='height: 45px;'></div>", unsafe_allow_html=True)

def show_login_page():
    """Display login page"""
    st.markdown('<div class="main-header"><h1>🔑 Login</h1></div>', unsafe_allow_html=True)
    
    with st.form("login_form"):
        username = st.text_input("Username", placeholder="Enter your username")
        password = st.text_input("Password", type="password", placeholder="Enter your password")
        
        col1, col2 = st.columns(2)
        with col1:
            submit = st.form_submit_button("Login", use_container_width=True)
        with col2:
            if st.form_submit_button("Back to Home", use_container_width=True):
                st.session_state.page = 'home'
                st.rerun()
        
        if submit:
            if username and password:
                success, message = login_user(username, password)
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
            else:
                st.warning("Please fill in all fields")
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.info("Don't have an account? Click 'Back to Home' and then 'Sign Up'")

def show_signup_page():
    """Display signup page"""
    st.markdown('<div class="main-header"><h1>✨ Create Account</h1></div>', unsafe_allow_html=True)
    
    with st.form("signup_form"):
        username = st.text_input("Username", placeholder="Choose a username")
        email = st.text_input("Email", placeholder="Enter your email")
        password = st.text_input("Password", type="password", placeholder="Create a password")
        confirm_password = st.text_input("Confirm Password", type="password", placeholder="Confirm your password")
        
        col1, col2 = st.columns(2)
        with col1:
            submit = st.form_submit_button("Create Account", use_container_width=True)
        with col2:
            if st.form_submit_button("Back to Home", use_container_width=True):
                st.session_state.page = 'home'
                st.rerun()
        
        if submit:
            if username and email and password and confirm_password:
                if password != confirm_password:
                    st.error("Passwords do not match")
                elif len(password) < 6:
                    st.error("Password must be at least 6 characters long")
                else:
                    success, message = signup_user(username, email, password)
                    if success:
                        st.success(message)
                        st.info("Please login with your new account")
                    else:
                        st.error(message)
            else:
                st.warning("Please fill in all fields")
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.info("Already have an account? Click 'Back to Home' and then 'Login'")

def show_generator_page():
    """Display content generator page"""
    st.markdown(f'<div class="main-header"><h1>🎨 Content Generator</h1><p style="margin: 0.5rem 0 0 0; color: #00d4aa;">Welcome, {st.session_state.username}!</p></div>', unsafe_allow_html=True)
    
    # Check API key
    if not groq_client:
        st.error("⚠️ Groq API key not configured. Please add your API key to the .env file and restart the application.")
        st.info("Get your free API key from: https://console.groq.com/keys")
        return
    
    # Input Section
    st.markdown("### 📝 Enter Your Topic")
    topic = st.text_input("", placeholder="e.g., Artificial Intelligence in Healthcare", label_visibility="collapsed")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📱 Select Platform")
        platform = st.selectbox("", ["Instagram", "Twitter", "WhatsApp", "LinkedIn", "Facebook"], label_visibility="collapsed")
    
    with col2:
        st.markdown("### 🌍 Select Language")
        language = st.selectbox("", ["English", "Spanish", "French", "German", "Hindi", "Japanese", "Arabic"], label_visibility="collapsed")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("✨ Generate Content", use_container_width=True):
        if topic:
            with st.spinner("🤖 AI is crafting your content..."):
                content = generate_content(topic, platform, language)
                
                # Display generated content
                st.markdown(f"""
                <div class="content-card">
                    <span class="platform-badge">{platform}</span>
                    <div class="content-text">{content}</div>
                </div>
                """, unsafe_allow_html=True)
                
                # Save to history
                save_to_history(st.session_state.username, topic, platform, language, content)
                
                # Copy button
                st.code(content, language=None)
                st.success("✅ Content generated successfully! Use the copy button above to copy the content.")
        else:
            st.warning("Please enter a topic")

def show_history_page():
    """Display content history page"""
    st.markdown(f'<div class="main-header"><h1>📚 Content History</h1><p style="margin: 0.5rem 0 0 0; color: #00d4aa;">Your generated content</p></div>', unsafe_allow_html=True)
    
    history = get_user_history(st.session_state.username)
    
    if not history:
        st.info("No content generated yet. Start creating content from the Generator page!")
        return
    
    # Reverse to show newest first
    history = list(reversed(history))
    
    # Filter options
    col1, col2 = st.columns(2)
    with col1:
        filter_platform = st.selectbox("Filter by Platform", ["All"] + ["Instagram", "Twitter", "WhatsApp", "LinkedIn", "Facebook"])
    with col2:
        filter_language = st.selectbox("Filter by Language", ["All"] + ["English", "Spanish", "French", "German", "Hindi", "Japanese", "Arabic"])
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Display history
    filtered_history = history
    if filter_platform != "All":
        filtered_history = [h for h in filtered_history if h['platform'] == filter_platform]
    if filter_language != "All":
        filtered_history = [h for h in filtered_history if h['language'] == filter_language]
    
    if not filtered_history:
        st.info("No content found with the selected filters")
        return
    
    for idx, item in enumerate(filtered_history):
        timestamp = datetime.fromisoformat(item['timestamp']).strftime("%B %d, %Y at %I:%M %p")
        
        st.markdown(f"""
        <div class="content-card">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
                <span class="platform-badge">{item['platform']} • {item['language']}</span>
                <span style="color: #888; font-size: 0.9rem;">{timestamp}</span>
            </div>
            <h3 style="color: #00d4aa; margin-bottom: 1rem;">📌 {item['topic']}</h3>
            <div class="content-text">{item['content']}</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.code(item['content'], language=None)
        st.markdown("<br>", unsafe_allow_html=True)

# ==================== MAIN APP ====================

def main():
    """Main application"""
    st.set_page_config(
        page_title="ContentCraft AI",
        page_icon="✨",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Load custom CSS
    load_custom_css()
    
    # Initialize session state
    init_session_state()
    
    # Sidebar Navigation
    with st.sidebar:
        st.markdown('<div class="main-header"><h1>✨ ContentCraft</h1></div>', unsafe_allow_html=True)
        
        if st.session_state.logged_in:
            st.markdown(f"### 👤 {st.session_state.username}")
            st.markdown("<br>", unsafe_allow_html=True)
            
            if st.button("🎨 Content Generator", use_container_width=True):
                st.session_state.page = 'generator'
                st.rerun()
            
            if st.button("📚 Content History", use_container_width=True):
                st.session_state.page = 'history'
                st.rerun()
            
            st.markdown("<br>" * 3, unsafe_allow_html=True)
            
            if st.button("🚪 Logout", use_container_width=True):
                logout_user()
                st.rerun()
        else:
            st.markdown("### 🌟 Navigation")
            st.markdown("<br>", unsafe_allow_html=True)
            
            if st.button("🏠 Home", use_container_width=True):
                st.session_state.page = 'home'
                st.rerun()
            
            if st.button("🔑 Login", use_container_width=True):
                st.session_state.page = 'login'
                st.rerun()
            
            if st.button("✨ Sign Up", use_container_width=True):
                st.session_state.page = 'signup'
                st.rerun()
        
        st.markdown("<br>" * 2, unsafe_allow_html=True)
        st.markdown("---")
        st.markdown("""
        <div style="text-align: center; color: #888; font-size: 0.9rem;">
            <p>Powered by</p>
            <p style="color: #00d4aa; font-weight: 600;">Groq Llama 3.3 70B</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Main Content Area
    if st.session_state.page == 'home':
        show_home_page()
    elif st.session_state.page == 'login':
        show_login_page()
    elif st.session_state.page == 'signup':
        show_signup_page()
    elif st.session_state.page == 'generator' and st.session_state.logged_in:
        show_generator_page()
    elif st.session_state.page == 'history' and st.session_state.logged_in:
        show_history_page()
    else:
        show_home_page()

if __name__ == "__main__":
    main()
