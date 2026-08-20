import { useEffect, useState } from 'react'
import { EmptyState, SectionHeader } from '../components/DashboardPrimitives'
import { ExcelImport } from '../components/ExcelImport'
import { clinicDoctors } from '../fixtures/clinicCatalog'
import { getDoctors, type Doctor } from '../services/catalogApi'
import type { CollectionState } from './catalogPageState'

type DoctorRow = Partial<Doctor> & Record<string, unknown>

function normalizeDoctor(row: DoctorRow, index: number): Doctor {
  const available = row.esta_disponible ?? row.disponible ?? row.Disponible

  return {
    id: Number(row.id) || Date.now() + index,
    nombre: String(row.nombre ?? row.Nombre ?? row.profesional ?? row.Profesional ?? ''),
    telefono: String(row.telefono ?? row.Telefono ?? 'No informado'),
    horario: String(row.horario ?? row.Horario ?? ''),
    esta_disponible: available === true || String(available).toLowerCase() === 'true' || String(available).toLowerCase() === 'sí',
  }
}

export function DoctorsPage() {
  const [state, setState] = useState<CollectionState<Doctor>>({
    data: clinicDoctors,
    loading: true,
    error: null,
  })
  const [notice, setNotice] = useState('Datos institucionales cargados localmente.')

  useEffect(() => {
    getDoctors()
      .then((data) => {
        if (data.length > 0) {
          setState({ data, loading: false, error: null })
          setNotice('Datos cargados desde el backend.')
        } else {
          setState({ data: clinicDoctors, loading: false, error: null })
        }
      })
      .catch(() => {
        setState({ data: clinicDoctors, loading: false, error: null })
      })
  }, [])

  const updateDoctor = (id: number, field: keyof Doctor, value: string | boolean) => {
    setState((current) => ({
      ...current,
      data: current.data.map((item) => item.id === id ? { ...item, [field]: value } : item),
    }))
    setNotice('Cambios locales sin guardar en backend.')
  }

  const importDoctors = (rows: DoctorRow[]) => {
    const imported = rows.map(normalizeDoctor).filter((item) => item.nombre)
    setState({ data: imported, loading: false, error: null })
    setNotice('Excel cargado localmente. Aún no se ha persistido en backend.')
  }

  return (
    <section className="catalog-page">
      <div className="catalog-page-heading">
        <div>
          <p className="eyebrow">EQUIPO MÉDICO</p>
          <h1>Doctores</h1>
          <p className="muted">Profesionales, especialidades y horarios de atención.</p>
        </div>
        <ExcelImport<Record<string, unknown>> onImport={importDoctors} description="" />
      </div>

      <section className="catalog-section">
        <div className="catalog-heading">
          <SectionHeader title="Doctores registrados" description="Datos institucionales, backend o Excel local." />
          <span className="catalog-note">{notice}</span>
        </div>
        {state.loading ? <EmptyState message="Cargando doctores..." /> : state.data.length === 0 ? <EmptyState message="No hay doctores para mostrar." /> : (
          <div className="catalog-table-wrap">
            <table className="catalog-table">
              <thead><tr><th>ESPECIALIDAD / PROFESIONAL</th><th>HORARIO</th><th>DISPONIBILIDAD</th></tr></thead>
              <tbody>
                {state.data.map((doctor) => (
                  <tr key={doctor.id}>
                    <td><input value={doctor.nombre} onChange={(event) => updateDoctor(doctor.id, 'nombre', event.target.value)} /></td>
                    <td><input value={doctor.horario} onChange={(event) => updateDoctor(doctor.id, 'horario', event.target.value)} /></td>
                    <td><label className="availability-toggle"><input type="checkbox" checked={doctor.esta_disponible} onChange={(event) => updateDoctor(doctor.id, 'esta_disponible', event.target.checked)} /> Disponible</label></td>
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
