from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import bookmarks, users  # Add users import

app = FastAPI(title="Bookmark Tracker API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(bookmarks.router, prefix="/api/bookmarks", tags=["bookmarks"])
