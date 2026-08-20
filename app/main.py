from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.modules.paciente.router import router as paciente_router
from app.modules.cliente.router import router as cliente_router
from app.modules.fuente.router import router as fuente_router
from app.modules.tratamiento.router import router as tratamiento_router
from app.modules.medico.router import router as medico_router
from app.modules.medico_tratamiento.router import (
    router as medico_tratamiento_router,
)
from app.modules.conversacion.router import router as conversacion_router
from app.modules.agendar_cita.router import router as agendar_cita_router

app = FastAPI(
    title="Annie Atai AI",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(paciente_router)
app.include_router(cliente_router)
app.include_router(fuente_router)
app.include_router(tratamiento_router)
app.include_router(medico_router)
app.include_router(medico_tratamiento_router)
app.include_router(conversacion_router)
app.include_router(agendar_cita_router)