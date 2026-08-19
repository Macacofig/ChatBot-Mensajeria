import asyncio

from app.core.database import AsyncSessionLocal
from app.modules.conversacion.repository import ConversacionRepository


async def main():
    async with AsyncSessionLocal() as db:
        repository = ConversacionRepository(db)

        # Crear conversación
        conversacion = await repository.crear(
            id_paciente=2,
            nombre_persona_atendida="Paciente Prueba",
            dolencia="Dolor de espalda",
            contexto="El paciente indica dolor lumbar desde hace varios días.",
            prioridad="Media",
            categoria="Solicitud de cita",
        )

        await db.commit()

        print(
            f"Conversación creada: "
            f"id={conversacion.id}, "
            f"paciente={conversacion.id_paciente}"
        )

        # Buscar por ID
        encontrada = await repository.obtener_por_id(
            conversacion.id
        )

        if encontrada:
            print(
                f"Conversación encontrada: "
                f"id={encontrada.id}, "
                f"dolencia={encontrada.dolencia}"
            )

        # Buscar conversaciones del paciente
        conversaciones = await repository.obtener_por_paciente(
            id_paciente=2
        )

        print(
            f"Conversaciones del paciente: "
            f"{len(conversaciones)}"
        )

        # Actualizar conversación
        actualizada = await repository.actualizar(
            conversacion.id,
            prioridad="Alta",
            motivo_derivacion_humano="El paciente solicita atención prioritaria.",
        )

        await db.commit()

        print(
            f"Conversación actualizada: "
            f"prioridad={actualizada.prioridad}, "
            f"motivo={actualizada.motivo_derivacion_humano}"
        )


if __name__ == "__main__":
    asyncio.run(main())