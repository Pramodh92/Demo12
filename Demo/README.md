# 🎨 ContentCraft AI

**AI-Powered Multi-Platform Content Generator**

Transform your ideas into engaging social media content across multiple platforms with the power of Groq's Llama 3.3 70B model.

---

## ✨ Features

- 🤖 **AI-Powered Content Generation** - Leveraging Groq's Llama 3.3 70B for intelligent content creation
- 📱 **Multi-Platform Support** - Instagram, Twitter, WhatsApp, LinkedIn, and Facebook
- 🌍 **Multi-Language** - Generate content in 7+ languages
- 🔐 **User Authentication** - Secure login and signup system
- 📚 **Content History** - Track and manage all your generated content
- 🎨 **Premium UI** - Dark aesthetic design with smooth animations

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Groq API key (free at [console.groq.com](https://console.groq.com/keys))

### Installation

1. **Clone or download this project**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Key**
   
   Open the `.env` file and add your Groq API key:
   ```
   GROQ_API_KEY=your_actual_api_key_here
   ```
   
   Get your free API key from: https://console.groq.com/keys

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   
   The app will automatically open at `http://localhost:8501`

---

## 📖 How to Use

### 1. Create an Account
- Click "Sign Up" on the home page
- Enter your username, email, and password
- Click "Create Account"

### 2. Login
- Click "Login" on the home page
- Enter your credentials
- Access the content generator

### 3. Generate Content
- Enter your topic (e.g., "Artificial Intelligence in Healthcare")
- Select your target platform (Instagram, Twitter, etc.)
- Choose your preferred language
- Click "Generate Content"
- Copy and use the generated content!

### 4. View History
- Navigate to "Content History" from the sidebar
- Filter by platform or language
- Review all your previously generated content

---

## 🎯 Supported Platforms

| Platform | Content Type |
|----------|-------------|
| **Instagram** | Captions with emojis + 20-30 hashtags |
| **Twitter** | Thread format (3-5 tweets) |
| **WhatsApp** | Conversational messages |
| **LinkedIn** | Professional posts with insights |
| **Facebook** | Engaging narrative posts |

---

## 🌍 Supported Languages

- English
- Spanish
- French
- German
- Hindi
- Japanese
- Arabic

---

## 📁 Project Structure

```
Demo/
├── app.py                    # Main application file
├── requirements.txt          # Python dependencies
├── .env                      # Environment configuration
├── README.md                # This file
├── users.json               # User data (auto-generated)
└── content_history.json     # Content history (auto-generated)
```

---

## 🔧 Configuration

### Environment Variables

The `.env` file contains:
- `GROQ_API_KEY` - Your Groq API key for content generation

### Data Storage

- **users.json** - Stores user credentials (passwords are hashed)
- **content_history.json** - Stores all generated content with metadata

---

## 🎨 Design Features

- **Dark Aesthetic Theme** - Deep purples, teals, and gradients
- **Modern Typography** - Google Fonts (Inter & Outfit)
- **Glassmorphism Effects** - Frosted glass UI elements
- **Smooth Animations** - Hover effects and transitions
- **Responsive Design** - Works on all screen sizes

---

## 🛠️ Technologies Used

- **Frontend**: Streamlit with custom CSS
- **Backend**: Python
- **AI Model**: Groq Llama 3.3 70B Versatile
- **Database**: JSON file storage
- **Authentication**: SHA-256 password hashing

---

## 📝 Notes

- The application stores data locally in JSON files
- API calls are made to Groq's servers (requires internet connection)
- Free tier API keys have rate limits - check Groq's documentation

---

## 🤝 Support

For issues or questions:
1. Check that your Groq API key is correctly configured
2. Ensure all dependencies are installed
3. Verify you have an active internet connection

---

## 📄 License

This project is open source and available for personal and commercial use.

---

**Built with ❤️ using Streamlit and Groq AI**
