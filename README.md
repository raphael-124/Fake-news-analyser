# 📰 News Analyser: AI-Powered Fake News Detection

**News Analyser** is a powerful platform designed to detect and categorize misinformation in the digital age. By combining a **FastAPI** backend with a modern **React** frontend, it provides users with real-time analysis of news articles using multiple AI models.

---

## Key Features

### Analysis Options
- **URL-to-Insight**: Automatically scrapes and cleans news content from any live URL using **BeautifulSoup**.
- **Raw Text Analysis**: Paste raw text directly into the analyzer for instant linguistic verification.

### AI Models
- **Logistic Regression**: High-speed traditional ML analysis.
- **Random Forest**: Robust ensemble learning for improved accuracy.
- **DistilRoBERTa Transformer**: State-of-the-art NLP for deep semantic understanding.

### Analysis History (New!)
- **Persistent Sidebar**: Automatically saves your last 10 analyses in a beautiful glassmorphism sidebar.
- **Data Persistence**: Uses `localStorage` to keep your history safe even after page refreshes.
- **Instant Reload**: Click any previous analysis to instantly view the results and model confidence again.

###  Modern UI
- **Glassmorphism Design**: High-end visual aesthetics with vibrant gradients and subtle blurs.
- **Responsive Layout**: Optimized for all screen sizes, from mobile to desktop.


## Technology Stack

### Backend
- **FastAPI**: Modern, high-performance web framework for Python.
- **Hugging Face**: Powering the NLP Transformer models.
- **Scikit-Learn**: Traditional machine learning pipelines.
- **BeautifulSoup**: Robust web scraping.

### Frontend
- **React 19**: Modern UI development with hooks and state management.
- **Vite 6**: Next-generation frontend tooling for speed.
- **Vanilla CSS**: Custom glassmorphism design system.

---

##  Getting Started

### Prerequisites
- Python 3.9+
- Node.js 18+
- npm

### Installation & Run
You can use the provided `start.bat` file (Windows) to launch both servers simultaneously:

1.  **Clone the Repo**:
    ```bash
    git clone https://github.com/raphael-124/Fake-news-analyser.git
    cd Fake-news-analyser
    ```
2.  **Launch Servers**:
    Double-click on **`start.bat`**.

Alternatively, run them manually:

1. **Configure environment** (optional — defaults work locally):
   ```bash
   cp .env.example .env
   cp frontend/.env.example frontend/.env
   ```
   Key variables: `VITE_API_URL` (frontend → backend URL, default `http://localhost:8000`) and `CORS_ORIGINS` (backend allowed origins, default `["*"]`). See `.env.example` and `backend/app/core/config.py`.

2. **Backend** (runs on http://localhost:8000, docs at `/docs`):
   ```bash
   cd backend
   python -m venv .venv
   source .venv/bin/activate          # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```

3. **Frontend** (runs on http://localhost:5173, in a second terminal):
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

### Windows one-click
`start.bat` launches both servers automatically.


## License
Distributed under the MIT License. See `LICENSE` for more information.

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to get started. Feel free to open an issue for bugs, ideas, or questions.

## Support

If you find this project useful, consider giving it a ⭐ on GitHub — it helps others discover it.
