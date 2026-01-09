# How to Run the Stock Analysis Project

## Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

## Step-by-Step Setup

### 1. Navigate to the Project Directory
```bash
cd STOCK-ANALYSIS
```

### 2. Create a Virtual Environment (Recommended)
**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables (Optional but Recommended)
The project uses OpenAI API for news processing. Create a `.env` file in the `STOCK-ANALYSIS` directory:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

**Note:** If you don't set this, the news AI processor will still run but won't be able to process news with AI.

### 5. Initialize the Stock Universe
This sets up the database with stock symbols and company names:
```bash
python -m agents.universe_init
```

### 6. Run Data Collection Pipelines
Run these agents to collect and process data:

```bash
# Fetch news articles
python -m agents.news_fetcher

# Process news with AI (requires OPENAI_API_KEY)
python -m agents.news_ai_processor

# Fetch price data
python -m agents.price_data_agent

# Build signals from collected data
python -m agents.signal_builder

# Generate AI reasoning
python -m agents.reasoning_agent
```

**Note:** You can run these in any order, but `signal_builder` and `reasoning_agent` depend on data from the other agents.

### 7. Launch the Dashboard
```bash
streamlit run dashboard.py
```

The dashboard will open in your default web browser, typically at `http://localhost:8501`

## Quick Start (Minimal Setup)

If you just want to see the dashboard quickly:

1. Install dependencies: `pip install -r requirements.txt`
2. Initialize universe: `python -m agents.universe_init`
3. Run at least one data agent: `python -m agents.price_data_agent`
4. Launch dashboard: `streamlit run dashboard.py`

## Troubleshooting

### "No stocks found" error in dashboard
- Make sure you've run `python -m agents.universe_init` first

### "No data available" warnings
- Run the data collection agents (news_fetcher, price_data_agent, etc.)
- Some agents may take a few minutes to fetch data

### OpenAI API errors
- Check that your `OPENAI_API_KEY` is set correctly in `.env` file
- The news AI processor will skip AI processing if the key is missing, but other features will work

### Database errors
- The database file is created automatically at `data/altdata.db`
- If you encounter issues, you can delete this file and re-run the initialization

## Project Structure
- `agents/` - Data collection and processing agents
- `db/` - Database connection utilities
- `data/` - SQLite database storage
- `config/` - Configuration files (stocks.json)
- `dashboard.py` - Streamlit web interface
- `main.py` - Main entry point (currently empty)

## Next Steps
- Explore different stocks in the dashboard
- Run data agents regularly to keep data fresh
- Check the README.md for more details about the architecture
