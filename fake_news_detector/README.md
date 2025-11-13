# 🔍 Fake News Detection Chatbot

An end-to-end Python application that uses AI to detect fake news. Built with **FastAPI** (backend) and **Streamlit** (frontend), powered by OpenAI's GPT models.

## 📋 Features

- **AI-Powered Classification**: Uses OpenAI GPT to analyze news text and classify as Fake, Real, or Unsure
- **Confidence Scoring**: Provides a confidence score (0.0-1.0) for each classification
- **Detailed Rationale**: Explains the reasoning behind each classification
- **Interactive UI**: Clean Streamlit interface with example buttons and visual feedback
- **RESTful API**: FastAPI backend with comprehensive error handling and validation

## 🏗️ Project Structure

```
fake_news_detector/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
├── backend/
│   ├── __init__.py
│   └── main.py              # FastAPI application
└── frontend/
    ├── __init__.py
    └── app.py               # Streamlit application
```

## 🚀 Setup Instructions

### 1. Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### 2. Installation

```bash
# Clone or navigate to the project directory
cd fake_news_detector

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

Create a `.env` file in the `fake_news_detector/` directory:

```bash
# Copy the example file
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```env
OPENAI_API_KEY=sk-your-actual-api-key-here
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_TEMPERATURE=0.3
```

## 🎮 Running the Application

### Option 1: Run Both Services Separately (Recommended)

**Terminal 1 - Start the Backend:**
```bash
cd fake_news_detector
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

The backend API will be available at: `http://localhost:8000`
- API docs: `http://localhost:8000/docs`
- Health check: `http://localhost:8000/health`

**Terminal 2 - Start the Frontend:**
```bash
cd fake_news_detector
streamlit run frontend/app.py
```

The Streamlit app will open automatically in your browser at: `http://localhost:8501`

### Option 2: Quick Start Script

Create a `run.sh` file (Linux/Mac):
```bash
#!/bin/bash
# Start backend in background
uvicorn backend.main:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start frontend
streamlit run frontend/app.py

# Cleanup on exit
kill $BACKEND_PID
```

Make it executable and run:
```bash
chmod +x run.sh
./run.sh
```

## 🧪 Testing the API

### Using curl:
```bash
curl -X POST "http://localhost:8000/classify" \
  -H "Content-Type: application/json" \
  -d '{"text": "Scientists discover that chocolate cures all diseases overnight"}'
```

### Using Python:
```python
import requests

response = requests.post(
    "http://localhost:8000/classify",
    json={"text": "Your news text here"}
)
print(response.json())
```

### Expected Response Format:
```json
{
  "label": "Fake",
  "confidence": 0.95,
  "rationale": "This claim is highly sensationalized and lacks scientific evidence."
}
```

## 📊 API Documentation

### Endpoints

#### `POST /classify`
Classify news text as Fake, Real, or Unsure.

**Request Body:**
```json
{
  "text": "string (minimum 10 characters)"
}
```

**Response:**
```json
{
  "label": "Fake" | "Real" | "Unsure",
  "confidence": 0.0-1.0,
  "rationale": "string"
}
```

#### `GET /health`
Check backend health and configuration status.

#### `GET /`
Root endpoint with API information.

## 🎯 Classification Criteria

The AI model evaluates news based on:

- **Fake**: Misinformation, sensationalist claims, impossible facts, known false narratives
- **Real**: Verifiable information, reasonable claims, proper sourcing indicators
- **Unsure**: Ambiguous content, lacks context, opinion-based, requires external verification

## 🔧 Troubleshooting

### Backend won't start
- Check if port 8000 is already in use: `lsof -i :8000`
- Verify your `.env` file exists and contains a valid `OPENAI_API_KEY`

### Frontend can't connect to backend
- Ensure backend is running on `http://localhost:8000`
- Check backend health: `curl http://localhost:8000/health`
- Verify no firewall is blocking port 8000

### API returns errors
- Check if OpenAI API key is valid and has credits
- Review the model name in `.env` (e.g., `gpt-3.5-turbo` or `gpt-4`)
- Check API logs in the terminal running uvicorn

### Import errors
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Verify you're in the correct directory when running commands

## 💡 Usage Tips

1. **For best results**: Provide complete headlines or at least 2-3 sentences
2. **Confidence scores**: Higher scores (>0.8) indicate stronger certainty
3. **Unsure classifications**: Common for opinion pieces or context-dependent claims
4. **API costs**: Using GPT-3.5-turbo is cost-effective; GPT-4 is more accurate but pricier

## 🔐 Security Notes

- Never commit your `.env` file with real API keys
- Use environment variables for sensitive configuration
- Consider rate limiting in production environments
- Validate and sanitize all user inputs

## 📝 Example Use Cases

1. **Headline Verification**: "Breaking: Scientists discover cure for aging"
2. **Social Media Claims**: "This one weird trick doctors don't want you to know"
3. **News Articles**: Paste full article text for comprehensive analysis
4. **Viral Content**: Check suspicious viral posts before sharing

## 🚀 Future Enhancements

- [ ] Add URL fetching to analyze news from links
- [ ] Implement caching to reduce API costs
- [ ] Add fact-checking source references
- [ ] Create browser extension
- [ ] Add multi-language support
- [ ] Implement rate limiting
- [ ] Add user feedback mechanism for improving accuracy

## 📄 License

This project is provided as-is for educational purposes.

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

---

**Built with ❤️ using FastAPI, Streamlit, and OpenAI GPT**
