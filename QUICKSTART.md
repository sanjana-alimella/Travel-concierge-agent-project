# Quick Start Guide - Travel Concierge Agent

## 🚀 1-Minute Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure API Key
```bash
# Option A: Create .env file (Recommended)
copy .env.example .env
# Then edit .env and add your OpenAI API key

# Option B: Set environment variable directly
# Windows PowerShell:
$env:OPENAI_API_KEY = "sk-your-key-here"

# Windows Command Prompt:
set OPENAI_API_KEY=sk-your-key-here

# macOS/Linux:
export OPENAI_API_KEY="sk-your-key-here"
```

### Step 3: Get OpenAI API Key
1. Go to https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy the key and save it
4. Add it to your .env file

### Step 4: Run the Application

**Windows:**
```bash
run.bat
```

**macOS/Linux:**
```bash
bash run.sh
```

**Or manually:**
```bash
streamlit run app.py
```

## 📱 Using the Application

1. **Enter Destination** - Type the city you want to visit
2. **Select Duration** - Choose how many days (1-30)
3. **Pick Budget Level** - Low, Medium, or High
4. **Choose Interests** - Select activities that interest you
5. **Click Generate** - Let AI create your plan
6. **Download** - Save your plan as a text file

## 🛠️ System Requirements

- Python 3.8 or higher
- 100 MB disk space
- Internet connection (for OpenAI API)
- Valid OpenAI API key

## 📦 What Gets Installed

- **streamlit** - Web framework
- **openai** - AI API client
- **langchain** - AI agent framework
- **python-dotenv** - Environment variable management
- **requests** - HTTP library
- **pydantic** - Data validation

## ❓ Common Issues

### "API key not found"
→ Check that your .env file exists and has OPENAI_API_KEY set

### "Module not found"
→ Run: `pip install -r requirements.txt`

### "Port 8501 already in use"
→ Run on a different port: `streamlit run app.py --server.port 8502`

### "Slow response"
→ This is normal - AI generation takes a few seconds

## 🔗 Useful Links

- **OpenAI API Keys**: https://platform.openai.com/api-keys
- **Streamlit Docs**: https://docs.streamlit.io/
- **LangChain Docs**: https://python.langchain.com/
- **OpenAI Docs**: https://platform.openai.com/docs

## 💡 Tips

- Start with 3-5 day trips for faster responses
- Be specific with destination names (e.g., "Bangkok" not "Thailand")
- Select 3-5 interests for best recommendations
- Budget level affects the type of accommodations and activities suggested

## 📞 Support

If you encounter issues:
1. Check your internet connection
2. Verify your API key is valid
3. Ensure all packages are installed: `pip install -r requirements.txt`
4. Check OpenAI status: https://status.openai.com/

Happy planning! ✈️🌍
