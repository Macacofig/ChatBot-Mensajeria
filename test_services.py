import pytest
from datetime import datetime

from app.core.database import AsyncSessionLocal

from app.modules.paciente.services import PacienteService
from app.modules.cliente.services import ClienteService
from app.modules.fuente.services import FuenteService
from app.modules.medico.services import MedicoService
from app.modules.tratamiento.services import TratamientoService
from app.modules.medico_tratamiento.services import MedicoTratamientoService
from app.modules.conversacion.services import ConversacionService
from app.modules.agendar_cita.services import AgendarCitaService


@pytest.mark.asyncio
async def test_services_completos():

    async with AsyncSessionLocal() as session:

        paciente_service = PacienteService(session)
        cliente_service = ClienteService(session)
        fuente_service = FuenteService(session)
        medico_service = MedicoService(session)
        tratamiento_service = TratamientoService(session)
        medico_tratamiento_service = MedicoTratamientoService(session)
        conversacion_service = ConversacionService(session)
        cita_service = AgendarCitaService(session)

        # =========================================================
        # 1. PACIENTE
        # =========================================================

        telefono = "+59170000999"

        paciente = await paciente_service.obtener_por_telefono(
            telefono
        )

        if paciente is None:
            paciente = await paciente_service.crear(
                nombre="Paciente Service Test",
                telefono=telefono,
            )

        assert paciente.id is not None
        assert paciente.telefono == telefono

        print(
            f"Paciente OK: "
            f"id={paciente.id}, "
            f"nombre={paciente.nombre}"
        )

        # =========================================================
        # 2. CLIENTE
        # =========================================================

        cliente = await cliente_service.registrar_uso(
            telefono=telefono,
            id_paciente=paciente.id,
        )

        assert cliente.id is not None
        assert cliente.telefono == telefono
        assert cliente.id_paciente == paciente.id
        assert cliente.cantidad_usos_app >= 1

        print(
            f"Cliente OK: "
            f"id={cliente.id}, "
            f"usos={cliente.cantidad_usos_app}"
        )

        # =========================================================
        # 3. FUENTE
        # =========================================================

        nombre_fuente = "TEST_META_ADS"

        fuente = await fuente_service.obtener_por_nombre(
            nombre_fuente
        )

        if fuente is None:
            fuente = await fuente_service.registrar_usuario(
                nombre=nombre_fuente,
                tipo="meta_ads",
                es_usuario_nuevo=True,
            )
        else:
            fuente = await fuente_service.registrar_usuario(
                nombre=nombre_fuente,
                tipo="meta_ads",
                es_usuario_nuevo=False,
            )

        assert fuente.id is not None
        assert fuente.nombre == nombre_fuente
        assert fuente.tipo == "meta_ads"
        assert fuente.cantidad_usuarios >= 1

        print(
            f"Fuente OK: "
            f"id={fuente.id}, "
            f"nombre={fuente.nombre}, "
            f"usuarios={fuente.cantidad_usuarios}"
        )

        # =========================================================
        # 4. TRATAMIENTO
        # =========================================================

        tratamiento = await tratamiento_service.crear(
            nombre="Consulta Service Test",
            tipo="especialidad",
            costo=100,
            descripcion="Tratamiento creado para prueba de services",
        )

        assert tratamiento.id is not None
        assert tratamiento.nombre == "Consulta Service Test"
        assert tratamiento.tipo == "especialidad"
        assert tratamiento.costo == 100

        print(
            f"Tratamiento OK: "
            f"id={tratamiento.id}, "
            f"nombre={tratamiento.nombre}"
        )

        # =========================================================
        # 5. MEDICO
        # =========================================================

        medico = await medico_service.crear(
            nombre="Dr. Service Test",
            telefono="+59170000888",
            horario="Lunes a Viernes 08:00-16:00",
        )

        assert medico.id is not None
        assert medico.nombre == "Dr. Service Test"
        assert medico.esta_disponible is True

        print(
            f"Medico OK: "
            f"id={medico.id}, "
            f"nombre={medico.nombre}"
        )

        # =========================================================
        # 6. MEDICO - TRATAMIENTO
        # =========================================================

        relacion = await medico_tratamiento_service.asignar_medico(
            id_medico=medico.id,
            id_tratamiento=tratamiento.id,
        )

        assert relacion.id is not None
        assert relacion.id_medico == medico.id
        assert relacion.id_tratamiento == tratamiento.id

        medicos = (
            await medico_tratamiento_service
            .obtener_medicos_por_tratamiento(
                tratamiento.id
            )
        )

        assert any(
            m.id == medico.id
            for m in medicos
        )

        print(
            f"MedicoTratamiento OK: "
            f"medico={medico.id}, "
            f"tratamiento={tratamiento.id}"
        )

        # =========================================================
        # 7. CONVERSACION
        # =========================================================

        conversacion = await conversacion_service.crear(
            id_paciente=paciente.id,
            nombre_persona_atendida="Paciente Service Test",
            dolencia="Dolor de espalda",
            contexto="Consulta realizada mediante WhatsApp",
            prioridad="Media",
            categoria="Solicitud de cita",
        )

        assert conversacion.id is not None
        assert conversacion.id_paciente == paciente.id
        assert conversacion.categoria == "Solicitud de cita"

        print(
            f"Conversacion OK: "
            f"id={conversacion.id}, "
            f"categoria={conversacion.categoria}"
        )

        # =========================================================
        # 8. CITA
        # =========================================================

        fecha_cita = datetime(
            2026,
            8,
            30,
            10,
            0,
        )

        cita = await cita_service.crear(
            id_tratamiento=tratamiento.id,
            id_medico=medico.id,
            id_paciente=paciente.id,
            horario_atencion="10:00 - 11:00",
            estado="PENDIENTE",
            fecha_cita=fecha_cita,
        )

        assert cita.id is not None
        assert cita.id_paciente == paciente.id
        assert cita.id_medico == medico.id
        assert cita.id_tratamiento == tratamiento.id
        assert cita.estado == "PENDIENTE"

        print(
            f"Cita OK: "
            f"id={cita.id}, "
            f"estado={cita.estado}"
        )

        # =========================================================
        # 9. ACTUALIZAR CITA
        # =========================================================

        cita = await cita_service.actualizar_estado(
            cita.id,
            "CONFIRMADA",
        )

        assert cita is not None
        assert cita.estado == "CONFIRMADA"

        print(
            f"Cita actualizada OK: "
            f"estado={cita.estado}"
        )

        # =========================================================
        # 10. COMMIT
        # =========================================================

        await session.commit()

        print(
            "\nTODOS LOS SERVICES FUNCIONAN CORRECTAMENTE"
        )