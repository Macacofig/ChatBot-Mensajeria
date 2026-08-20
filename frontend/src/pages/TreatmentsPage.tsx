import { useEffect, useState } from 'react'
import { EmptyState, SectionHeader } from '../components/DashboardPrimitives'
import { ExcelImport } from '../components/ExcelImport'
import { clinicTreatments } from '../fixtures/clinicCatalog'
import { getTreatments, type Treatment } from '../services/catalogApi'
import type { CollectionState } from './catalogPageState'

type TreatmentRow = Partial<Treatment> & Record<string, unknown>

function normalizeTreatment(row: TreatmentRow, index: number): Treatment {
  return {
    id: Number(row.id) || Date.now() + index,
    nombre: String(row.nombre ?? row.Nombre ?? row.tratamiento ?? row.Tratamiento ?? ''),
    descripcion: String(row.descripcion ?? row.Descripcion ?? row.descripción ?? '') || null,
    tipo: String(row.tipo ?? row.Tipo ?? row.especialidad ?? row.Especialidad ?? ''),
    costo: String(row.costo ?? row.Costo ?? row.precio ?? row.Precio ?? 'No informado'),
  }
}

export function TreatmentsPage() {
  const [state, setState] = useState<CollectionState<Treatment>>({
    data: clinicTreatments,
    loading: true,
    error: null,
  })
  const [notice, setNotice] = useState('Datos institucionales cargados localmente.')

  useEffect(() => {
    getTreatments()
      .then((data) => {
        if (data.length > 0) {
          setState({ data, loading: false, error: null })
          setNotice('Datos cargados desde el backend.')
        } else {
          setState({ data: clinicTreatments, loading: false, error: null })
        }
      })
      .catch(() => {
        setState({ data: clinicTreatments, loading: false, error: null })
      })
  }, [])

  const updateTreatment = (id: number, field: keyof Treatment, value: string) => {
    setState((current) => ({
      ...current,
      data: current.data.map((item) => item.id === id ? { ...item, [field]: value } : item),
    }))
    setNotice('Cambios locales sin guardar en backend.')
  }

  const importTreatments = (rows: TreatmentRow[]) => {
    const imported = rows.map(normalizeTreatment).filter((item) => item.nombre)
    setState({ data: imported, loading: false, error: null })
    setNotice('Excel cargado localmente. Aún no se ha persistido en backend.')
  }

  return (
    <section className="catalog-page">
      <div className="catalog-page-heading">
        <div>
          <p className="eyebrow">CATÁLOGO CLÍNICO</p>
          <h1>Tratamientos</h1>
          <p className="muted">Especialidades, servicios y estudios ofrecidos por Annie Atai.</p>
        </div>
        <ExcelImport<Record<string, unknown>> onImport={importTreatments} description="" />
      </div>

      <section className="catalog-section">
        <div className="catalog-heading">
          <SectionHeader title="Tratamientos registrados" description="Datos institucionales, backend o Excel local." />
          <span className="catalog-note">{notice}</span>
        </div>
        {state.loading ? <EmptyState message="Cargando tratamientos..." /> : state.data.length === 0 ? <EmptyState message="No hay tratamientos para mostrar." /> : (
          <div className="catalog-table-wrap">
            <table className="catalog-table">
              <thead><tr><th>TRATAMIENTO</th><th>TIPO / ESPECIALIDAD</th><th>COSTO</th></tr></thead>
              <tbody>
                {state.data.map((treatment) => (
                  <tr key={treatment.id}>
                    <td><input value={treatment.nombre} onChange={(event) => updateTreatment(treatment.id, 'nombre', event.target.value)} /></td>
                    <td><input value={treatment.tipo} onChange={(event) => updateTreatment(treatment.id, 'tipo', event.target.value)} /></td>
                    <td><input value={String(treatment.costo)} onChange={(event) => updateTreatment(treatment.id, 'costo', event.target.value)} /></td>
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
