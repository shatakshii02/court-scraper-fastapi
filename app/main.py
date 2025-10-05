from fastapi import FastAPI
from app.database import Base, engine
from app.routes import case, causelist, watchlist

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Court Scraper API 🚀", version="0.1.0")

# Routers
app.include_router(case.router)
app.include_router(causelist.router)
app.include_router(watchlist.router)

@app.get("/")
def home():
    return {"message": "Court Scraper API running 🚀"}
