# 🚀 Quick Start Guide

Get the Socratic Dialogue Tutor running in 5 minutes!

## Prerequisites

- Python 3.8+
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- Terminal/Command Prompt
- Modern web browser

## Step-by-Step Setup

### 1️⃣ Get the Code

```bash
# If using git
git clone <repository-url>
cd socratic-dialogue-tutor

# Or extract if you have a zip file
```

### 2️⃣ Set Up Environment

#### On macOS/Linux:

```bash
# Make run script executable
chmod +x run.sh

# Run the application
./run.sh
```

#### On Windows:

```bash
# Just double-click run.bat
# Or run from command prompt:
run.bat
```

The script will automatically:
- ✅ Create virtual environment
- ✅ Install dependencies
- ✅ Create .env file from template
- ✅ Start the server

### 3️⃣ Add Your API Key

1. **Stop the server** (Ctrl+C)

2. **Edit the `.env` file**:
   ```bash
   # On macOS/Linux
   nano .env
   
   # On Windows
   notepad .env
   ```

3. **Replace the placeholder** with your actual OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```

4. **Save and close** the file

### 4️⃣ Start the Application

#### On macOS/Linux:
```bash
./run.sh
```

#### On Windows:
```bash
run.bat
```

### 5️⃣ Open in Browser

Navigate to:
```
http://localhost:5000
```

You should see the welcome screen! 🎉

## Your First Dialogue

1. **Click "Begin Your Dialogue"**

2. **Choose a topic** (try "What is Justice?" for beginners)

3. **Read the opening question carefully**

4. **Type your honest thoughts** - don't worry about being "right"

5. **Engage with the questions** - the tutor will guide you deeper

6. **End the dialogue** when you're ready to see your feedback

## Manual Setup (Alternative)

If you prefer manual setup:

### 1. Create Virtual Environment
```bash
python -m venv venv

# Activate it
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
```bash
cp .env.example .env
# Edit .env with your OpenAI API key
```

### 4. Run Application
```bash
python app.py
```

## Troubleshooting

### Problem: "OpenAI API key not set"
**Solution**: Make sure you've added your API key to the `.env` file

### Problem: "Module not found" errors
**Solution**: 
```bash
pip install -r requirements.txt
```

### Problem: "Port 5000 already in use"
**Solution**: Change port in `.env`:
```
PORT=5001
```

### Problem: Server won't start
**Solution**: Check if you have Python 3.8+:
```bash
python --version
```

### Problem: Frontend not loading
**Solution**: 
1. Check if server is running
2. Try clearing browser cache
3. Check browser console for errors (F12)

## Configuration Options

Edit `.env` to customize:

```bash
# API Settings
OPENAI_API_KEY=your_key_here

# Server Settings
PORT=5000
FLASK_ENV=development

# Model Settings (optional)
LLM_MODEL=gpt-4
LLM_TEMPERATURE=0.7
MAX_TOKENS=500
```

## Testing the Setup

### Quick Test

1. **Start server**
2. **Open browser to** `http://localhost:5000`
3. **Check browser console** (F12) for errors
4. **Click "Begin Your Dialogue"** - should load topics
5. **Start a topic** - should get opening question

### API Test

You can test the API directly:

```bash
# Get topics
curl http://localhost:5000/api/topics

# Health check
curl http://localhost:5000/health
```

## Next Steps

✅ **Read the README.md** for detailed features and architecture

✅ **Try different topics** to explore the range of dialogues

✅ **Experiment with responses** - the tutor adapts to your reasoning

✅ **Review your summaries** to track your growth

✅ **Read ARCHITECTURE.md** to understand how it works

## Tips for Best Experience

💡 **Take your time** - The Socratic method rewards thoughtful reflection

💡 **Be honest** - Share your actual reasoning, not what you think is "correct"

💡 **Embrace confusion** - Confusion is the beginning of learning

💡 **Question yourself** - Try to spot your own assumptions

💡 **Evolve your thinking** - It's okay to change your mind

## Getting Help

- **Check logs** in the terminal where the server is running
- **Browser console** (F12) shows frontend errors
- **Read error messages** carefully - they usually point to the issue
- **Check your API key** is valid and has credits

## Common Commands

```bash
# Start server
python app.py

# Stop server
Ctrl+C

# Install new package
pip install package-name
pip freeze > requirements.txt

# Reset environment
deactivate
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Development Mode

For development with auto-reload:

```bash
# In .env
FLASK_ENV=development

# Run
python app.py
```

The server will automatically reload when you change code!

---

**Enjoy your journey into critical thinking! 🎓**

Questions? Issues? Check the README.md or open an issue.
