from backend.api.routes import app
from backend.database.database import init_db


@app.on_event("startup")
def startup_event():
    print("Initializing DurableOps...")
    init_db()
    print("DurableOps database is ready!")