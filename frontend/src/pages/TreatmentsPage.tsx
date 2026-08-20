import { useEffect, useState } from 'react'
import { getTreatments, type Treatment } from '../services/catalogApi'
import { EmptyState, SectionHeader } from '../components/DashboardPrimitives'
import type { CollectionState } from './catalogPageState'

function CollectionMessage({ state }: { state: CollectionState<Treatment> }) {
  if (state.loading) {
    return <EmptyState message="Cargando tratamientos..." />
  }

  if (state.error) {
    return <EmptyState message={state.error} />
  }

  if (state.data.length === 0) {
    return <EmptyState message="No hay tratamientos registrados en la base de datos." />
  }

  return null
}

export function TreatmentsPage() {
  const [state, setState] = useState<CollectionState<Treatment>>({
    data: [],
    loading: true,
    error: null,
  })

  useEffect(() => {
    getTreatments()
      .then((data) => setState({ data, loading: false, error: null }))
      .catch((error: Error) => setState({ data: [], loading: false, error: error.message }))
  }, [])

  const message = <CollectionMessage state={state} />

  return (
    <section className="catalog-page">
      <div className="catalog-page-heading">
        <div>
          <p className="eyebrow">CATÁLOGO CLÍNICO</p>
          <h1>Tratamientos</h1>
          <p className="muted">Tratamientos y tipos registrados por la clínica.</p>
        </div>
        <span className="catalog-note">La carga desde Excel requiere un endpoint del backend.</span>
      </div>

      <section className="catalog-section">
        <SectionHeader title="Tratamientos registrados" description="Información proveniente de /tratamientos/" />
        {message ?? (
          <div className="catalog-table-wrap">
            <table className="catalog-table">
              <thead>
                <tr>
                  <th>TRATAMIENTO</th>
                  <th>TIPO / ESPECIALIDAD</th>
                  <th>DESCRIPCIÓN</th>
                  <th>COSTO</th>
                </tr>
              </thead>
              <tbody>
                {state.data.map((treatment) => (
                  <tr key={treatment.id}>
                    <td>{treatment.nombre}</td>
                    <td>{treatment.tipo}</td>
                    <td>{treatment.descripcion ?? 'Sin descripción'}</td>
                    <td>{treatment.costo}</td>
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
