import type { Doctor, Treatment } from '../services/catalogApi'

// Datos institucionales proporcionados por la clínica.
// TODO: reemplazar por datos persistidos del backend cuando exista la importación Excel.

const specialties = [
  'Medicina General', 'Medicina Familiar', 'Medicina Interna', 'Medicina Aeronáutica',
  'Cardiología', 'Endocrinología', 'Gastroenterología', 'Neumología', 'Neurología',
  'Reumatología', 'Dermatología', 'Ginecología', 'Pediatría', 'Pediatría Hematología',
  'Pediatría Infectología', 'Cirugía', 'Traumatología', 'Urología',
  'Otorrinolaringología', 'Medicina Estética', 'Medicina Alternativa', 'Podología',
  'Psiquiatría', 'Psicología', 'Fonoaudiología', 'Nutrición',
]

const supportServices = [
  'Ecografía', 'Ecografía obstétrica', 'Ecografía abdominal', 'Ecografía renal y vías urinarias',
  'Ecografía prostática', 'Ecografía pélvica', 'Ecografía transvaginal', 'Ecografía mamaria',
  'Ecografía de tiroides y cuello', 'Ecografía testicular', 'Ecografía de partes blandas',
  'Ecografía musculoesquelética', 'Ecografía Doppler color', 'Laboratorio', 'UNIMAGEN',
  'Enfermería', 'Ambulancia',
]

const complementaryServices = [
  'Fisioterapia y Kinesiología', 'Podología', 'Medicina Alternativa', 'Ozonoterapia',
  'Plasma Rico en Plaquetas (PRP)', 'Medicina Estética', 'Psicología', 'Psiquiatría',
  'Nutrición', 'Fonoaudiología',
]

const pricedUltrasounds: Array<[string, string]> = [
  ['Ecografía abdominal', '220'], ['Ecografía renal y vías urinarias', '220'],
  ['Ecografía de próstata', '200'], ['Ecografía renal, vías urinarias y próstata', '320'],
  ['Ecografía pélvica', '220'], ['Ecografía transvaginal', '220'],
  ['Obstétrica general', '220'], ['Obstétrica inicial', '220'],
  ['Obstétrica cromosómica, 11 a 14 semanas', '350'], ['Obstétrica morfológica', '350'],
  ['Doppler obstétrica materno-fetal', '500'], ['Perfil biofísico', '220'],
  ['Doppler placentario', '250'], ['Ecografía mamaria', '250'],
  ['Ecografía de tiroides', '220'], ['Ecografía de tiroides y cuello', '300'],
  ['Ecografía testicular', '280'], ['Ecografía de partes blandas', '250'],
  ['Hombro unilateral', '220'], ['Hombro bilateral', '310'], ['Rodilla unilateral', '220'],
  ['Rodilla bilateral', '310'], ['Tobillo unilateral', '260'], ['Tobillo bilateral', '410'],
  ['Codo unilateral', '260'], ['Codo bilateral', '410'], ['Muñeca unilateral', '260'],
  ['Muñeca bilateral', '410'], ['Doppler testicular', '350'],
  ['Doppler de miembros inferiores venoso unilateral', '450'],
  ['Doppler de miembros inferiores venoso bilateral', '900'],
  ['Doppler arterial unilateral', '450'], ['Doppler arterial bilateral', '900'],
]

const toTreatment = (name: string, tipo: string, id: number, costo: string | null = null): Treatment => ({
  id,
  nombre: name,
  descripcion: null,
  tipo,
  costo: costo ?? 'No informado',
})

export const clinicTreatments: Treatment[] = [
  ...specialties.map((name, index) => toTreatment(name, 'Especialidad médica', index + 1)),
  ...supportServices.map((name, index) => toTreatment(name, 'Diagnóstico y apoyo', specialties.length + index + 1)),
  ...complementaryServices.map((name, index) => toTreatment(name, 'Rehabilitación y complementario', specialties.length + supportServices.length + index + 1)),
  ...pricedUltrasounds.map(([name, cost], index) => toTreatment(name, 'Ecografía', specialties.length + supportServices.length + complementaryServices.length + index + 1, `Bs ${cost}`)),
]

const doctorRows: Array<[string, string, string]> = [
  ['Enfermería', 'Lic. Valeria Flores y Lic. Helen Teran', 'Lunes a domingo / Emergencias'],
  ['Enfermería', 'Lic. Rocío Arroyo y Estefanía Lopez', 'Lunes a domingo'],
  ['Medicina General', 'Dra. Gisela Cayo - Dr. Revollo - Dr. Jorge Limachi', 'Lunes a viernes: 14:00–20:00. Sábados: 09:00–12:00. Domingo: 08:00–15:00'],
  ['Medicina General', 'Dra. Alison Flores Rocha / Dra. Ingrid Medrano', 'Lunes a viernes: 08:00–14:00. Sábados: 14:00–18:00. Domingo: 08:00–15:00'],
  ['Cardiología', 'Dr. Carlos López López', 'Lunes a viernes: 14:00–18:00 y a llamado'],
  ['Cardiología', 'Dr. Edgar López López', 'Lunes a viernes: 14:00–18:00 y a llamado'],
  ['Otorrinolaringología', 'Dr. Jorge Medina', 'Martes: 09:00–12:00. Jueves: 15:00–18:00. Domingos y feriados a llamado'],
  ['Endocrinología', 'Dra. Ana Angulo', 'Lunes a viernes a llamado'],
  ['Dermatología', 'Dr. Magnoil Vacadiez', 'Lunes a viernes: 17:00–19:00 y a llamado'],
  ['Gastroenterología', 'Dr. Osmar Oporto Pérez', 'Lunes: 17:00–20:00. Viernes: 15:00–18:00'],
  ['Ginecología', 'Dra. Daneliz Ala', 'Lunes a viernes: 12:30–21:00'],
  ['Ecografía', 'Dr. Marisol', 'Lunes a viernes: 08:00–10:00 y 15:00–19:00'],
  ['Pediatría Hematología', 'Dr. Ventura Quintana Henry Cristian', 'Lunes a viernes: 14:00–16:00'],
  ['Pediatría Infectología', 'Dra. Kenia Castro', 'Horarios a coordinar'],
  ['Pediatría', 'Dra. Elizabeth Rivero', 'Horarios a coordinar'],
  ['Traumatología', 'Dr. Gustavo Balderrama Uriona', 'Lunes a viernes: 18:00–20:00'],
  ['Urología', 'Dr. Daniel Ayala Careaga', 'Lunes a viernes: 12:00–14:00'],
  ['Reumatología', 'Dra. Mónica Cuellar Arnez', 'Lunes a viernes: 18:30–20:00'],
  ['Nutrición', 'Lic. Jessica Herbas', 'Lunes a viernes: 14:00–18:00'],
  ['Neumología', 'Dr. Miguel Palenque', 'Lunes a viernes: 18:00–20:00'],
  ['Fisioterapia y Kinesiología', 'Lic. Paola Aguila Abud', 'Lunes a viernes: 08:00–18:00'],
  ['Psicología CESAM', 'CESAM', 'Lunes a sábado: 08:00–18:00'],
  ['Psicología Annie', 'Lic. Adelina Claudia Vasques Vallejos', 'Horarios a coordinar'],
  ['Psiquiatría', 'Dra. Soraire Baldivieso Jeaneth', 'Lunes a viernes: 13:00–20:00'],
  ['Psiquiatría', 'Dr. Ernesto Málaga', 'Lunes a viernes: 14:00–16:00'],
  ['Psiquiatría', 'Dra. Luana Rodrigues', 'Lunes a viernes: 08:00–12:00'],
  ['Fonoaudiología', 'Lic. Ninoska Zuna', 'Horarios a coordinar'],
  ['Medicina Interna', 'Dr. José Luis Vargas', 'Horarios a coordinar'],
  ['UNIMAGEN', 'Lic. Mónica Schnurpfeil', 'Horarios a coordinar'],
  ['Laboratorio', 'Laboratorio', 'Lunes a sábado: 08:00–16:00'],
]

export const clinicDoctors: Doctor[] = doctorRows.map(([specialty, name, schedule], index) => ({
  id: index + 1,
  nombre: name,
  telefono: 'No informado',
  horario: `${specialty}: ${schedule}`,
  esta_disponible: true,
}))
