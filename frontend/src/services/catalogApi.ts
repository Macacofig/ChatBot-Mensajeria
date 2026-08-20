export type Treatment = {
  id: number
  nombre: string
  descripcion: string | null
  tipo: string
  costo: number | string
}

export type Doctor = {
  id: number
  nombre: string
  telefono: string
  horario: string
  esta_disponible: boolean
}

const API_BASE_URL = (import.meta.env.VITE_API_URL ?? '/api').replace(/\/$/, '')

async function getCollection<T>(resource: string): Promise<T[]> {
  let response: Response

  try {
    response = await fetch(`${API_BASE_URL}/${resource}/`)
  } catch {
    throw new Error(`No se pudo conectar con el backend en ${API_BASE_URL}.`)
  }

  if (!response.ok) {
    throw new Error(`No se pudo cargar ${resource}. Código ${response.status}.`)
  }

  return response.json() as Promise<T[]>
}

export function getTreatments() {
  return getCollection<Treatment>('tratamientos')
}

export function getDoctors() {
  return getCollection<Doctor>('medicos')
}
