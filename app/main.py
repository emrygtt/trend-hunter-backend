from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Router imports
from app.routers import google, reddit, twitter, tiktok, search

app = FastAPI(title="Trend Hunter API", version="1.0.0")

# CORS ayarları (React frontend'in bağlanabilmesi için)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Gerekirse ileride domain eklenir
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Router'ları bağlama
app.include_router(google.router)
app.include_router(reddit.router)
app.include_router(twitter.router)
app.include_router(tiktok.router)
app.include_router(search.router)

@app.get("/")
def root():
    return {"message": "Trend Hunter Backend is running 🚀"}
