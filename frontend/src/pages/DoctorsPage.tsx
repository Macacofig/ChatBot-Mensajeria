import { useEffect, useState } from 'react'
import { getDoctors, type Doctor } from '../services/catalogApi'
import { EmptyState, SectionHeader } from '../components/DashboardPrimitives'
import type { CollectionState } from './catalogPageState'

function CollectionMessage({ state }: { state: CollectionState<Doctor> }) {
  if (state.loading) {
    return <EmptyState message="Cargando doctores..." />
  }

  if (state.error) {
    return <EmptyState message={state.error} />
  }

  if (state.data.length === 0) {
    return <EmptyState message="No hay doctores registrados en la base de datos." />
  }

  return null
}

export function DoctorsPage() {
  const [state, setState] = useState<CollectionState<Doctor>>({
    data: [],
    loading: true,
    error: null,
  })

  useEffect(() => {
    getDoctors()
      .then((data) => setState({ data, loading: false, error: null }))
      .catch((error: Error) => setState({ data: [], loading: false, error: error.message }))
  }, [])

  const message = <CollectionMessage state={state} />

  return (
    <section className="catalog-page">
      <div className="catalog-page-heading">
        <div>
          <p className="eyebrow">EQUIPO MÉDICO</p>
          <h1>Doctores</h1>
          <p className="muted">Doctores y horarios registrados por la clínica.</p>
        </div>
        <span className="catalog-note">La carga desde Excel requiere un endpoint del backend.</span>
      </div>

      <section className="catalog-section">
        <SectionHeader title="Doctores registrados" description="Información proveniente de /medicos/" />
        {message ?? (
          <div className="catalog-table-wrap">
            <table className="catalog-table">
              <thead>
                <tr>
                  <th>DOCTOR</th>
                  <th>TELÉFONO</th>
                  <th>HORARIO</th>
                  <th>DISPONIBILIDAD</th>
                </tr>
              </thead>
              <tbody>
                {state.data.map((doctor) => (
                  <tr key={doctor.id}>
                    <td>{doctor.nombre}</td>
                    <td>{doctor.telefono}</td>
                    <td>{doctor.horario}</td>
                    <td>
                      <span className={doctor.esta_disponible ? 'status disponible' : 'status no-disponible'}>
                        {doctor.esta_disponible ? 'Disponible' : 'No disponible'}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </section>
  )
}
