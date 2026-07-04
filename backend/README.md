# CivicSense AI Backend

FastAPI backend for the CivicSense AI system.

## Quick Start

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create and activate virtual environment:**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Create `.env` file:**
```bash
# Copy the example file
# Windows
copy .env.example .env
# Linux/Mac
cp .env.example .env
```

5. **Run the server:**
```bash
# Option 1: Using uvicorn
uvicorn main:app --reload

# Option 2: Using Python
python main.py

# Option 3: Using run script
python run.py
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Project Structure

```
backend/
├── app/
│   ├── api/           # API route handlers
│   ├── core/          # Core configuration and database
│   ├── ingestion/     # Multi-channel ingestion modules
│   ├── ml/            # ML/AI models and services
│   ├── models/        # SQLAlchemy database models
│   ├── schemas/       # Pydantic schemas
│   └── services/      # Business logic services
├── main.py           # Main FastAPI application
├── run.py            # Run script
└── requirements.txt  # Python dependencies
```

## Important Notes

- Make sure you're running from the `backend/` directory, not from `backend/app/`
- The `main.py` file should be in the `backend/` root directory
- Python will look for the `app` module from the backend directory

