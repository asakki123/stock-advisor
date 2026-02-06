from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from services.market_data import get_all_rankings

app = FastAPI(title="Stock Advisor API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Stock Advisor API is running. Go to /api/rankings"}

@app.get("/api/rankings")
def get_rankings():
    """Get all stock rankings with AI analysis"""
    return get_all_rankings()

@app.get("/health")
def health_check():
    return {"status": "ok"}
