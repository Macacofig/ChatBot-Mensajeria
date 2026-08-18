import asyncio

from sqlalchemy import select

from app.core.database import AsyncSessionLocal
from app.modules.tratamiento.models import Tratamiento
from app.modules.medico.models import Medico
from app.modules.medico_tratamiento.models import MedicoTratamiento
from app.modules.paciente.models import Paciente
from app.modules.cliente.models import Cliente
from app.modules.conversacion.models import Conversacion
from app.modules.agendar_cita.models import AgendarCita
from datetime import datetime

async def main():
    async with AsyncSessionLocal() as session:
        try:
            print("=== PRUEBA DE MODELOS ===")

            # 1. Tratamiento
            tratamiento = Tratamiento(
                nombre="Consulta de Medicina General",
                descripcion="Consulta médica general",
                tipo="especialidad",
                costo=100.00,
            )

            session.add(tratamiento)
            await session.flush()

            print(f"✓ Tratamiento creado: ID={tratamiento.id}")

            # 2. Médico
            medico = Medico(
                nombre="Dr. Médico Prueba",
                telefono="70000000",
                horario="Lunes a Viernes 08:00-16:00",
                esta_disponible=True,
            )

            session.add(medico)
            await session.flush()

            print(f"✓ Médico creado: ID={medico.id}")

            # 3. Relación médico-tratamiento
            medico_tratamiento = MedicoTratamiento(
                id_medico=medico.id,
                id_tratamiento=tratamiento.id,
            )

            session.add(medico_tratamiento)
            await session.flush()

            print("✓ Relación médico-tratamiento creada")

            # 4. Paciente
            paciente = Paciente(
                nombre="Paciente Prueba",
                telefono="71111111",
            )

            session.add(paciente)
            await session.flush()

            print(f"✓ Paciente creado: ID={paciente.id}")

            # 5. Cliente
            cliente = Cliente(
                telefono="71111111",
                id_paciente=paciente.id,
                cantidad_usos_app=1,
                cantidad_citas=0,
            )

            session.add(cliente)
            await session.flush()

            print(f"✓ Cliente creado: ID={cliente.id}")

            # 6. Conversación
            conversacion = Conversacion(
                id_paciente=paciente.id,
                nombre_persona_atendida="Paciente Prueba",
                dolencia="Dolor de espalda",
                contexto="El paciente solicita orientación.",
                prioridad="Media",
                categoria="Solicitud de cita",
                motivo_derivacion_humano=None,
            )

            session.add(conversacion)
            await session.flush()

            print(f"✓ Conversación creada: ID={conversacion.id}")

            # 7. Cita
            cita = AgendarCita(
                id_tratamiento=tratamiento.id,
                id_medico=medico.id,
                id_paciente=paciente.id,
                horario_atencion="08:00-09:00",
                estado="Pendiente",
                fecha_cita=datetime(2026, 8, 20, 8, 0),
            )

            session.add(cita)
            await session.flush()

            print(f"✓ Cita creada: ID={cita.id}")

            await session.commit()

            print("\n=== TODO CORRECTO ===")

        except Exception as e:
            await session.rollback()

            print("\n=== ERROR ===")
            print(type(e).__name__)
            print(e)


if __name__ == "__main__":
    asyncio.run(main())