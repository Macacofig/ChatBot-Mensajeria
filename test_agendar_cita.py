import asyncio
from datetime import datetime

from app.core.database import AsyncSessionLocal
from app.modules.agendar_cita.repository import AgendarCitaRepository


async def main():
    async with AsyncSessionLocal() as db:

        repository = AgendarCitaRepository(db)

        # Crear cita
        cita = await repository.crear(
            id_tratamiento=2,
            id_medico=2,
            id_paciente=2,
            horario_atencion="08:00 - 09:00",
            estado="PENDIENTE",
            fecha_cita=datetime(2026, 8, 25, 9, 0),
        )

        await db.commit()

        print(
            f"Cita creada: "
            f"id={cita.id}, "
            f"paciente={cita.id_paciente}, "
            f"medico={cita.id_medico}, "
            f"tratamiento={cita.id_tratamiento}"
        )

        # Buscar por ID
        encontrada = await repository.obtener_por_id(
            cita.id
        )

        if encontrada:
            print(
                f"Cita encontrada: "
                f"id={encontrada.id}, "
                f"estado={encontrada.estado}"
            )

        # Buscar citas del paciente
        citas_paciente = await repository.obtener_por_paciente(
            id_paciente=2
        )

        print(
            f"Citas del paciente: "
            f"{len(citas_paciente)}"
        )

        # Buscar citas del médico
        citas_medico = await repository.obtener_por_medico(
            id_medico=2
        )

        print(
            f"Citas del médico: "
            f"{len(citas_medico)}"
        )

        # Cambiar estado
        actualizada = await repository.actualizar_estado(
            id_cita=cita.id,
            estado="CONFIRMADA",
        )

        await db.commit()

        print(
            f"Cita actualizada: "
            f"estado={actualizada.estado}"
        )


if __name__ == "__main__":
    asyncio.run(main())