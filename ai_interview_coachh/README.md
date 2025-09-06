# AI Interview Coach

An AI-powered interview practice tool using Google Gemini API.

## Features
- **Backend (Flask)**: Generates questions and evaluates answers.
- **Frontend (Streamlit)**: Simple UI for interacting with the backend.

## Setup

### 1. Clone the repository
```bash
git clone <repo-url>
cd ai_interview_coach
```

### 2. Add API Key
Edit `.env`:
```ini
GOOGLE_API_KEY=your_google_api_key_here
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Backend
```bash
cd backend
python app.py
```

### 5. Run Frontend
In a new terminal:
```bash
cd frontend
streamlit run streamlit_app.py
```

## API Endpoints
**POST** `/generate_question`
```json
{
  "role": "Data Scientist",
  "difficulty": "easy"
}
```

**POST** `/evaluate_answer`
```json
{
  "question": "...",
  "answer": "...",
  "role": "Data Scientist"
}
```
