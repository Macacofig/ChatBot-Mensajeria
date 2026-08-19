from datetime import date, datetime
from decimal import Decimal

import pytest
import pytest_asyncio

from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest_asyncio.fixture
async def client():
    transport = ASGITransport(app=app)

    async with AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        yield client


@pytest.mark.asyncio
async def test_endpoints_completos(client):

    # ============================================================
    # PACIENTE
    # ============================================================

    telefono = "+59170000111"

    response = await client.post(
        "/pacientes/",
        json={
            "nombre": "Paciente Endpoint Test",
            "telefono": telefono,
            "fecha_nacimiento": "2000-01-15",
        },
    )

    print("\nPaciente POST:", response.status_code)
    print(response.json())

    assert response.status_code == 201

    paciente = response.json()
    id_paciente = paciente["id"]

    assert paciente["nombre"] == "Paciente Endpoint Test"
    assert paciente["telefono"] == telefono

    # GET por ID
    response = await client.get(
        f"/pacientes/{id_paciente}"
    )

    print("Paciente GET:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == id_paciente

    # GET por teléfono
    response = await client.get(
        f"/pacientes/telefono/{telefono}"
    )

    print("Paciente teléfono:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == id_paciente

    # ============================================================
    # CLIENTE
    # ============================================================

    response = await client.post(
        "/clientes/uso",
        json={
            "telefono": telefono,
            "id_paciente": id_paciente,
        },
    )

    print("\nCliente uso:", response.status_code)
    print(response.json())

    assert response.status_code == 200

    cliente = response.json()
    id_cliente = cliente["id"]

    assert cliente["telefono"] == telefono

    # GET cliente por ID
    response = await client.get(
        f"/clientes/{id_cliente}"
    )

    print("Cliente GET:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == id_cliente

    # GET cliente por teléfono
    response = await client.get(
        f"/clientes/telefono/{telefono}"
    )

    print("Cliente teléfono:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == id_cliente

    # ============================================================
    # FUENTE
    # ============================================================

    response = await client.post(
        "/fuentes/usuario",
        json={
            "nombre": "TEST_ENDPOINT_META",
            "tipo": "meta_ads",
            "es_usuario_nuevo": True,
        },
    )

    print("\nFuente POST:", response.status_code)
    print(response.json())

    assert response.status_code == 200

    fuente = response.json()
    id_fuente = fuente["id"]

    assert fuente["nombre"] == "TEST_ENDPOINT_META"

    # GET fuente por ID
    response = await client.get(
        f"/fuentes/{id_fuente}"
    )

    print("Fuente GET:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == id_fuente

    # GET fuente por nombre
    response = await client.get(
        "/fuentes/nombre/TEST_ENDPOINT_META"
    )

    print("Fuente nombre:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == id_fuente

    # ============================================================
    # TRATAMIENTO
    # ============================================================

    response = await client.post(
        "/tratamientos/",
        json={
            "nombre": "Tratamiento Endpoint Test",
            "descripcion": "Tratamiento creado mediante endpoint",
            "tipo": "especialidad",
            "costo": 150,
        },
    )

    print("\nTratamiento POST:", response.status_code)
    print(response.json())

    assert response.status_code == 201

    tratamiento = response.json()
    id_tratamiento = tratamiento["id"]

    assert tratamiento["nombre"] == "Tratamiento Endpoint Test"

    # GET tratamiento
    response = await client.get(
        f"/tratamientos/{id_tratamiento}"
    )

    print("Tratamiento GET:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == id_tratamiento

    # GET todos
    response = await client.get(
        "/tratamientos/"
    )

    print("Tratamientos GET:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    # GET por tipo
    response = await client.get(
        "/tratamientos/tipo/especialidad"
    )

    print("Tratamientos tipo:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    # ============================================================
    # MEDICO
    # ============================================================

    response = await client.post(
        "/medicos/",
        json={
            "nombre": "Dr. Endpoint Test",
            "telefono": "+59170000222",
            "horario": "Lunes a Viernes 08:00-16:00",
            "esta_disponible": True,
        },
    )

    print("\nMédico POST:", response.status_code)
    print(response.json())

    assert response.status_code == 201

    medico = response.json()
    id_medico = medico["id"]

    assert medico["nombre"] == "Dr. Endpoint Test"

    # GET médico
    response = await client.get(
        f"/medicos/{id_medico}"
    )

    print("Médico GET:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == id_medico

    # GET todos
    response = await client.get(
        "/medicos/"
    )

    print("Médicos GET:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    # GET disponibles
    response = await client.get(
        "/medicos/disponibles"
    )

    print("Médicos disponibles:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    # ============================================================
    # MEDICO - TRATAMIENTO
    # ============================================================

    response = await client.post(
        "/medico-tratamiento/",
        json={
            "id_medico": id_medico,
            "id_tratamiento": id_tratamiento,
        },
    )

    print("\nMédico-Tratamiento POST:", response.status_code)
    print(response.json())

    assert response.status_code == 201

    relacion = response.json()
    id_relacion = relacion["id"]

    assert relacion["id_medico"] == id_medico
    assert relacion["id_tratamiento"] == id_tratamiento

    # GET relación
    response = await client.get(
        f"/medico-tratamiento/{id_relacion}"
    )

    print("Médico-Tratamiento GET:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == id_relacion

    # GET relaciones por tratamiento
    response = await client.get(
        f"/medico-tratamiento/tratamiento/{id_tratamiento}"
    )

    print("Relaciones por tratamiento:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    # GET médicos por tratamiento
    response = await client.get(
        f"/medico-tratamiento/tratamiento/{id_tratamiento}/medicos"
    )

    print("Médicos por tratamiento:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    # ============================================================
    # CONVERSACIÓN
    # ============================================================

    response = await client.post(
        "/conversaciones/",
        json={
            "id_paciente": id_paciente,
            "nombre_persona_atendida": "Paciente Endpoint Test",
            "dolencia": "Dolor de espalda",
            "contexto": "Consulta realizada mediante WhatsApp",
            "prioridad": "Media",
            "categoria": "Solicitud de cita",
            "motivo_derivacion_humano": None,
        },
    )

    print("\nConversación POST:", response.status_code)
    print(response.json())

    assert response.status_code == 201

    conversacion = response.json()
    id_conversacion = conversacion["id"]

    assert conversacion["id_paciente"] == id_paciente

    # GET conversación
    response = await client.get(
        f"/conversaciones/{id_conversacion}"
    )

    print("Conversación GET:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == id_conversacion

    # GET conversaciones paciente
    response = await client.get(
        f"/conversaciones/paciente/{id_paciente}"
    )

    print("Conversaciones paciente:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    # PATCH conversación
    response = await client.patch(
        f"/conversaciones/{id_conversacion}",
        json={
            "prioridad": "Alta",
            "categoria": "Derivación a humano",
        },
    )

    print("Conversación PATCH:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["prioridad"] == "Alta"

    # ============================================================
    # AGENDAR CITA
    # ============================================================

    response = await client.post(
        "/citas/",
        json={
            "id_tratamiento": id_tratamiento,
            "id_medico": id_medico,
            "id_paciente": id_paciente,
            "horario_atencion": "10:00 - 11:00",
            "estado": "PENDIENTE",
            "fecha_cita": "2026-09-01T10:00:00",
        },
    )

    print("\nCita POST:", response.status_code)
    print(response.json())

    assert response.status_code == 201

    cita = response.json()
    id_cita = cita["id"]

    assert cita["id_paciente"] == id_paciente
    assert cita["id_medico"] == id_medico
    assert cita["id_tratamiento"] == id_tratamiento
    assert cita["estado"] == "PENDIENTE"

    # GET cita
    response = await client.get(
        f"/citas/{id_cita}"
    )

    print("Cita GET:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == id_cita

    # GET citas paciente
    response = await client.get(
        f"/citas/paciente/{id_paciente}"
    )

    print("Citas paciente:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    # GET citas médico
    response = await client.get(
        f"/citas/medico/{id_medico}"
    )

    print("Citas médico:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert isinstance(response.json(), list)

    # PATCH estado
    response = await client.patch(
        f"/citas/{id_cita}/estado",
        json={
            "estado": "CONFIRMADA",
        },
    )

    print("Cita PATCH:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["estado"] == "CONFIRMADA"

    print("\n========================================")
    print("TODOS LOS ENDPOINTS FUNCIONAN")
    print("========================================")