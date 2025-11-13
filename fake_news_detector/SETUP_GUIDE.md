# 🚀 Quick Setup Guide

## Step-by-Step Setup (5 minutes)

### 1️⃣ Install Dependencies
```bash
cd fake_news_detector
pip install -r requirements.txt
```

### 2️⃣ Configure OpenAI API Key
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your OpenAI API key
# Get your key from: https://platform.openai.com/api-keys
nano .env  # or use any text editor
```

Your `.env` should look like:
```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_TEMPERATURE=0.3
```

### 3️⃣ Start Backend (Terminal 1)
```bash
cd fake_news_detector
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

### 4️⃣ Start Frontend (Terminal 2)
```bash
cd fake_news_detector
streamlit run frontend/app.py
```

The app will open automatically at `http://localhost:8501`

## ✅ Verify Setup

### Test Backend API:
```bash
curl http://localhost:8000/health
```

Should return:
```json
{
  "status": "healthy",
  "openai_configured": true,
  "model": "gpt-3.5-turbo"
}
```

### Test Classification:
```bash
curl -X POST http://localhost:8000/classify \
  -H "Content-Type: application/json" \
  -d '{"text": "Scientists discover that chocolate cures all diseases overnight"}'
```

## 🎯 Usage Examples

Once both services are running, open your browser to `http://localhost:8501` and try:

**Example 1 - Fake News:**
```
Scientists prove that 5G towers cause coronavirus and turn people into zombies overnight.
```

**Example 2 - Real News:**
```
NASA successfully launches James Webb Space Telescope to study the early universe and distant galaxies.
```

**Example 3 - Unsure:**
```
Local politician promises to fix all problems if elected.
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000
# Kill the process
kill -9 <PID>
```

### OpenAI API Error
- Verify your API key is correct
- Check you have credits: https://platform.openai.com/account/usage
- Ensure there are no extra spaces in `.env`

### Module Not Found
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### Frontend Can't Connect
- Ensure backend is running on port 8000
- Check `http://localhost:8000/health` in browser
- Verify firewall isn't blocking connections

## 💰 Cost Estimates

Using GPT-3.5-turbo (default):
- ~$0.001-0.002 per classification
- 1000 classifications ≈ $1-2

Using GPT-4:
- ~$0.03-0.06 per classification
- 1000 classifications ≈ $30-60

## 📚 Next Steps

1. Try different news headlines and articles
2. Experiment with the confidence scores
3. Review the API documentation at `http://localhost:8000/docs`
4. Check out the full README.md for advanced features

## 🆘 Need Help?

- Check the full README.md for detailed documentation
- Review FastAPI docs: `http://localhost:8000/docs`
- Test API health: `http://localhost:8000/health`
