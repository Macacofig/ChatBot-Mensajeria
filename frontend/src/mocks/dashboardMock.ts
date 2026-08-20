// TODO: reemplazar este archivo por datos reales de un endpoint de analítica del backend.

export type DashboardMetric = {
  label: string
  value: string
  detail: string
}

export type DashboardOrigin = {
  name: string
  percentage: number
}

export type DashboardPriority = {
  level: 'baja' | 'media' | 'alta' | 'critica'
  count: number
}

export type DashboardActivity = {
  day: string
  messages: number
  appointments: number
}

export const mockMessageMetrics: DashboardMetric[] = [
  { label: 'Mensajes recibidos', value: '142', detail: 'Últimos 7 días' },
  { label: 'Mensajes pendientes', value: '14', detail: 'Requieren revisión' },
  { label: 'Tiempo promedio de primera respuesta', value: '8 s', detail: 'Últimos 7 días' },
]

export const mockAppointmentMetrics: DashboardMetric[] = [
  { label: 'Citas solicitadas', value: '34', detail: 'Últimos 7 días' },
  { label: 'Citas confirmadas', value: '24', detail: 'Últimos 7 días' },
  { label: 'Citas canceladas', value: '3', detail: 'Últimos 7 días' },
]

export const mockOrigins: DashboardOrigin[] = [
  { name: 'Facebook orgánico', percentage: 38 },
  { name: 'Meta Ads', percentage: 27 },
  { name: 'Instagram orgánico/pagado', percentage: 13 },
  { name: 'WhatsApp directo', percentage: 22 },
]

export const mockPriorities: DashboardPriority[] = [
  { level: 'baja', count: 18 },
  { level: 'media', count: 11 },
  { level: 'alta', count: 5 },
  { level: 'critica', count: 2 },
]

export const mockActivity: DashboardActivity[] = [
  { day: 'Lun', messages: 78, appointments: 22 },
  { day: 'Mar', messages: 96, appointments: 28 },
  { day: 'Mié', messages: 70, appointments: 19 },
  { day: 'Jue', messages: 108, appointments: 31 },
  { day: 'Vie', messages: 89, appointments: 24 },
  { day: 'Sáb', messages: 121, appointments: 35 },
  { day: 'Hoy', messages: 142, appointments: 24 },
]
