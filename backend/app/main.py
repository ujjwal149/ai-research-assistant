from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router

#Create FastAPI application instance
app = FastAPI(
    title = "AI Research Assistant",
    description="An Agentic AI research applicaton",
    version="1.0.0"

)

#CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5137"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

#Register API routes
app.include_router(api_router,prefix="/api/v1")

@app.get("/",tags=["Root"])
async def root():
    return{
        "message": "Welcome to AI Research Assistant API",
        "documentation": "/docs"
    }

