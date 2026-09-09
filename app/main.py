from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import students, subjects, class_analysis

app = FastAPI(title="Student Result Analysis API")

# CORS — required because your Lovable frontend will run on a different
# origin (e.g. localhost:5173 or a vercel.app domain) than this API.
# Without this, the browser blocks every request from the frontend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # tighten this to your actual frontend URL once deployed
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(students.router, prefix="/students", tags=["Students"])
app.include_router(subjects.router, prefix="/subjects", tags=["Subjects"])
app.include_router(class_analysis.router, prefix="/class", tags=["Class"])