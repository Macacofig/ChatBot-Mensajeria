import asyncio

from app.core.database import AsyncSessionLocal

from app.modules.paciente.repository import PacienteRepository
from app.modules.cliente.repository import ClienteRepository
from app.modules.fuente.repository import FuenteRepository
from app.modules.tratamiento.repository import TratamientoRepository
from app.modules.medico.repository import MedicoRepository
from app.modules.medico_tratamiento.repository import (
    MedicoTratamientoRepository,
)


async def main():
    async with AsyncSessionLocal() as session:

        # =========================
        # PACIENTE
        # =========================

        paciente_repo = PacienteRepository(session)

        paciente = await paciente_repo.create(
            nombre="Paciente Prueba",
            telefono="+59170000001",
        )

        print(
            f"Paciente creado: "
            f"id={paciente.id}, "
            f"nombre={paciente.nombre}"
        )

        paciente_encontrado = await paciente_repo.get_by_telefono(
            "+59170000001"
        )

        print(
            f"Paciente encontrado: "
            f"id={paciente_encontrado.id}"
        )

        # =========================
        # CLIENTE
        # =========================

        cliente_repo = ClienteRepository(session)

        cliente = await cliente_repo.create(
            telefono="+59170000001",
            id_paciente=paciente.id,
        )

        print(
            f"Cliente creado: "
            f"id={cliente.id}, "
            f"usos={cliente.cantidad_usos_app}"
        )

        await cliente_repo.incrementar_usos(cliente)

        print(
            f"Usos después del incremento: "
            f"{cliente.cantidad_usos_app}"
        )

        # =========================
        # FUENTE
        # =========================

        fuente_repo = FuenteRepository(session)

        fuente = await fuente_repo.create(
            nombre="Campaña_Prueba",
            tipo="meta_ads",
        )

        await fuente_repo.incrementar_usuarios(fuente)
        await fuente_repo.incrementar_usuarios_nuevos(fuente)

        print(
            f"Fuente: {fuente.nombre} | "
            f"usuarios={fuente.cantidad_usuarios} | "
            f"nuevos={fuente.cantidad_usuarios_nuevos}"
        )

        # =========================
        # TRATAMIENTO
        # =========================

        tratamiento_repo = TratamientoRepository(session)

        tratamiento = await tratamiento_repo.create(
            nombre="Consulta General",
            descripcion="Consulta médica general de prueba",
            tipo="especialidad",
            costo=100,
        )

        print(
            f"Tratamiento creado: "
            f"id={tratamiento.id}, "
            f"nombre={tratamiento.nombre}"
        )

        # =========================
        # MEDICO
        # =========================

        medico_repo = MedicoRepository(session)

        medico = await medico_repo.create(
            nombre="Dr. Prueba",
            telefono="+59170000002",
            horario="Lunes a Viernes 08:00-16:00",
        )

        print(
            f"Médico creado: "
            f"id={medico.id}, "
            f"nombre={medico.nombre}"
        )

        # =========================
        # MEDICO - TRATAMIENTO
        # =========================

        relacion_repo = MedicoTratamientoRepository(session)

        relacion = await relacion_repo.create(
            id_medico=medico.id,
            id_tratamiento=tratamiento.id,
        )

        print(
            f"Relación creada: "
            f"id={relacion.id}"
        )

        medicos = await relacion_repo.get_medicos_by_tratamiento(
            tratamiento.id
        )

        print("Médicos que realizan el tratamiento:")

        for medico_resultado in medicos:
            print(
                f"  - {medico_resultado.id}: "
                f"{medico_resultado.nombre}"
            )

        # =========================
        # COMMIT
        # =========================

        await session.commit()

        print("\nPrueba completada correctamente.")


if __name__ == "__main__":
    asyncio.run(main())