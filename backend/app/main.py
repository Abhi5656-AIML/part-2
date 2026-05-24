from fastapi import FastAPI

from app.api.farmer_routes import (
    router as farmer_router
)

from app.api.weather_routes import (
    router as weather_router
)

from app.api.crop_stage_routes import (
    router as crop_stage_router
)

from app.api.advisory_routes import (
    router as advisory_router
)

from app.api.chat_routes import (
    router as chat_router
)



from app.slm.rag.retriever import (
    Retriever
)

Retriever.initialize()

app = FastAPI(
    title="Farmer Advisory AI System",
    version="1.0.0"
)

app.include_router(farmer_router)

app.include_router(weather_router)

app.include_router(crop_stage_router)

app.include_router(advisory_router)

app.include_router(chat_router)



@app.get("/")
def root():

    return {

        "message":
            "Farmer AI Backend Running"
    }