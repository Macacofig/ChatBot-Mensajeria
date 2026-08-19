import { useState } from 'react'
import './App.css'

// ─────────────────────────────────────────────────────────────
// Tipos
// ─────────────────────────────────────────────────────────────
type Appointment = {
  patient: string
  specialty: string
  doctor: string
  time: string
  channel: string
  status: 'Confirmada' | 'Pendiente' | 'Cancelada'
  initials: string
}

type PriorityLevel = 'baja' | 'media' | 'alta' | 'critica'

type AttentionItem = {
  name: string
  reason: string
  priority: PriorityLevel
  avatarClass: string
  initials: string
}

type OriginSource = {
  name: string
  value: number
  color: string
}

type FunnelStage = {
  label: string
  count: number
}

type SpecialtyPerf = {
  name: string
  citas: number
  conversion: number
}

// ─────────────────────────────────────────────────────────────
// Data (placeholder — se conecta al backend/CRM ya integrado)
// ─────────────────────────────────────────────────────────────
const navItems: [string, string][] = [
  ['Resumen', '⌂'],
  ['Conversaciones', '◌'],
  ['Citas', '□'],
  ['Leads', '↗'],
  ['Pacientes', '♙'],
]

const appointments: Appointment[] = [
  { patient: 'Valentina Rojas', specialty: 'Dermatologia', doctor: 'Dra. Lucia Mendez', time: '09:30', channel: 'WhatsApp', status: 'Confirmada', initials: 'VR' },
  { patient: 'Carlos Villanueva', specialty: 'Cardiologia', doctor: 'Dr. Mateo Silva', time: '10:15', channel: 'Meta Ads', status: 'Pendiente', initials: 'CV' },
  { patient: 'Ana Torres', specialty: 'Ginecologia', doctor: 'Dra. Sofia Paz', time: '11:00', channel: 'Instagram', status: 'Confirmada', initials: 'AT' },
  { patient: 'Jorge Quispe', specialty: 'Traumatologia', doctor: 'Dr. Raul Vargas', time: '11:45', channel: 'Facebook organico', status: 'Confirmada', initials: 'JQ' },
]

const attentionItems: AttentionItem[] = [
  { name: 'Lucia Martinez', reason: 'Posible urgencia: dolor intenso', priority: 'critica', avatarClass: 'peach', initials: 'LM' },
  { name: 'Roberto Salinas', reason: 'Solicita hablar con un especialista', priority: 'alta', avatarClass: 'lavender', initials: 'RS' },
  { name: 'Elena Cabrera', reason: 'Reclamo por cobro duplicado', priority: 'media', avatarClass: 'mint', initials: 'EC' },
  { name: 'Jorge Nunez', reason: 'Consulta sobre disponibilidad', priority: 'baja', avatarClass: 'peach', initials: 'JN' },
]

const originSources: OriginSource[] = [
  { name: 'Facebook organico', value: 38, color: 'var(--teal)' },
  { name: 'Meta Ads', value: 27, color: 'var(--navy)' },
  { name: 'WhatsApp directo', value: 22, color: 'var(--sky)' },
  { name: 'Instagram', value: 13, color: 'var(--amber)' },
]

const funnelStages: FunnelStage[] = [
  { label: 'Mensajes', count: 142 },
  { label: 'Leads', count: 96 },
  { label: 'Interes', count: 71 },
  { label: 'Cita pendiente', count: 34 },
  { label: 'Cita confirmada', count: 24 },
  { label: 'Atencion realizada', count: 19 },
]

const specialtyPerf: SpecialtyPerf[] = [
  { name: 'Traumatologia', citas: 34, conversion: 36 },
  { name: 'Cardiologia', citas: 28, conversion: 29 },
  { name: 'Dermatologia', citas: 22, conversion: 41 },
  { name: 'Ginecologia', citas: 19, conversion: 33 },
  { name: 'Medicina general', citas: 15, conversion: 25 },
  { name: 'Pediatria', citas: 11, conversion: 30 },
]

const activityDays = ['Lun', 'Mar', 'Mie', 'Jue', 'Vie', 'Sab', 'Hoy']
const msgsPerDay = [78, 96, 70, 108, 89, 121, 142]
const citasPerDay = [22, 28, 19, 31, 24, 35, 24]

const priorityLabel: Record<PriorityLevel, string> = {
  baja: 'Baja',
  media: 'Media',
  alta: 'Alta',
  critica: 'Critica',
}

// ─────────────────────────────────────────────────────────────
// Componente
// ─────────────────────────────────────────────────────────────
function App() {
  const [activeNav, setActiveNav] = useState('Resumen')
  const [range, setRange] = useState('Ultimos 7 dias')

  const maxActivity = Math.max(...msgsPerDay)
  const maxFunnel = funnelStages[0].count
  const maxSpecialty = Math.max(...specialtyPerf.map((s) => s.citas))

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark" />
          <div>
            <strong>annie</strong>
            <span>ATENCION INTELIGENTE</span>
          </div>
        </div>
        <div className="workspace-label">MEDICOS UNIDOS</div>
        <nav>
          {navItems.map(([label, icon]) => (
            <button
              key={label}
              className={activeNav === label ? 'nav-item active' : 'nav-item'}
              onClick={() => setActiveNav(label)}
            >
              <span className="nav-icon">{icon}</span>
              {label}
              {label === 'Conversaciones' && <span className="nav-count">14</span>}
            </button>
          ))}
        </nav>
        <div className="sidebar-bottom">
          <button className="nav-item">
            <span className="nav-icon">⚙</span>Configuracion
          </button>
          <div className="profile">
            <div className="avatar small">AM</div>
            <div>
              <strong>Admin Medico</strong>
              <span>Administrador</span>
            </div>
            <span className="dots">•••</span>
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div className="breadcrumb">
            Annie <span>/</span> {activeNav}
          </div>
          <div className="top-actions">
            <button className="icon-button" aria-label="Notificaciones">
              ♧<i />
            </button>
            <div className="avatar">AM</div>
          </div>
        </header>

        <div className="content-wrap">
          {/* ── Bienvenida ── */}
          <section className="welcome-row">
            <div>
              <p className="eyebrow">MARTES, 18 DE AGOSTO DE 2026</p>
              <h1>Buenos dias, Admin.</h1>
              <p className="muted">Resumen de la actividad de Annie en tu centro medico hoy.</p>
            </div>
            <button className="primary-button">+ Nueva cita</button>
          </section>

          {/* ── KPIs principales ── */}
          <section className="stats-grid">
            <article className="stat-card">
              <div className="stat-icon navy">◌</div>
              <div>
                <span>Mensajes recibidos hoy</span>
                <strong>142</strong>
                <small className="positive">↑ 12.4% <em>vs. ayer</em></small>
              </div>
            </article>
            <article className="stat-card">
              <div className="stat-icon teal">✓</div>
              <div>
                <span>Atendidos por la IA</span>
                <strong>89%</strong>
                <small className="neutral">118 de 142 sin intervencion</small>
              </div>
            </article>
            <article className="stat-card">
              <div className="stat-icon sky">◉</div>
              <div>
                <span>Citas confirmadas hoy</span>
                <strong>24</strong>
                <small className="positive">↑ 8.0% <em>vs. ayer</em></small>
              </div>
            </article>
            <article className="stat-card">
              <div className="stat-icon red">↗</div>
              <div>
                <span>Conversion mensaje → cita</span>
                <strong>31.4%</strong>
                <small className="positive">↑ 4.6% <em>vs. semana pasada</em></small>
              </div>
            </article>
          </section>

          {/* ── Metricas secundarias ── */}
          <section className="metric-strip">
            <div className="metric">
              <span>1ra respuesta</span>
              <strong>8<small>seg</small></strong>
            </div>
            <div className="metric">
              <span>Tiempo de resolucion</span>
              <strong>4<small>min 12s</small></strong>
            </div>
            <div className="metric">
              <span>Leads generados</span>
              <strong>96</strong>
            </div>
            <div className="metric">
              <span>Derivadas a humano</span>
              <strong>14</strong>
            </div>
            <div className="metric">
              <span>Satisfaccion del usuario</span>
              <strong>4.7<small>/5</small></strong>
            </div>
          </section>

          {/* ── Actividad + Atencion requerida ── */}
          <section className="overview-grid">
            <article className="panel chart-panel">
              <div className="panel-header">
                <div>
                  <h2>Actividad de conversaciones</h2>
                  <p className="muted">Mensajes recibidos y citas generadas por dia</p>
                </div>
                <select value={range} onChange={(event) => setRange(event.target.value)}>
                  <option>Ultimos 7 dias</option>
                  <option>Este mes</option>
                  <option>Ultimo trimestre</option>
                </select>
              </div>
              <div className="chart">
                <div className="y-labels">
                  <span>{maxActivity}</span>
                  <span>{Math.round(maxActivity * 0.75)}</span>
                  <span>{Math.round(maxActivity * 0.5)}</span>
                  <span>{Math.round(maxActivity * 0.25)}</span>
                  <span>0</span>
                </div>
                <div className="chart-area">
                  <div className="grid-lines"><i /><i /><i /><i /><i /></div>
                  <div className="bars">
                    {msgsPerDay.map((value, index) => (
                      <div className="bar-group" key={activityDays[index]}>
                        <div className="bar msgs" style={{ height: `${(value / maxActivity) * 100}%` }} />
                        <div className="bar citas" style={{ height: `${(citasPerDay[index] / maxActivity) * 100}%` }} />
                        <span>{activityDays[index]}</span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
              <div className="legend">
                <span><i className="legend-dot navy-dot" />Mensajes recibidos</span>
                <span><i className="legend-dot teal-dot" />Citas generadas</span>
              </div>
            </article>

            <article className="panel attention-panel">
              <div className="panel-header">
                <div>
                  <h2>Requieren atencion</h2>
                  <p className="muted">Conversaciones priorizadas por Annie</p>
                </div>
                <button className="text-button">Ver todas →</button>
              </div>
              {attentionItems.map((item) => (
                <div className="attention-item" key={item.name}>
                  <div className={`avatar ${item.avatarClass}`}>{item.initials}</div>
                  <div>
                    <strong>{item.name}</strong>
                    <p>{item.reason}</p>
                  </div>
                  <span className={`priority ${item.priority}`}>
                    {item.priority === 'critica' && <i className="pulse" />}
                    {priorityLabel[item.priority]}
                  </span>
                </div>
              ))}
            </article>
          </section>

          {/* ── Origen de contactos + Embudo de conversion ── */}
          <section className="overview-grid reverse">
            <article className="panel origin-panel">
              <div className="panel-header">
                <div>
                  <h2>Origen de los contactos</h2>
                  <p className="muted">Organico vs. publicidad pagada</p>
                </div>
              </div>
              {originSources.map((source) => (
                <div className="origin-row" key={source.name}>
                  <span className="origin-dot" style={{ background: source.color }} />
                  <span className="origin-name">{source.name}</span>
                  <div className="origin-track">
                    <div className="origin-fill" style={{ width: `${source.value}%`, background: source.color }} />
                  </div>
                  <span className="origin-pct">{source.value}%</span>
                </div>
              ))}
              <div className="origin-total">
                <span>Contactos totales (7 dias)</span>
                <strong>612</strong>
              </div>
            </article>

            <article className="panel funnel-panel">
              <div className="panel-header">
                <div>
                  <h2>Embudo de conversion</h2>
                  <p className="muted">Mensaje → lead → interes → cita → atencion</p>
                </div>
              </div>
              {funnelStages.map((stage, index) => {
                const prev = index > 0 ? funnelStages[index - 1].count : null
                const drop = prev ? Math.round((stage.count / prev) * 100) : null
                return (
                  <div className="funnel-row" key={stage.label}>
                    <span className="funnel-label">{stage.label}</span>
                    <div className="funnel-track">
                      <div className="funnel-fill" style={{ width: `${(stage.count / maxFunnel) * 100}%` }} />
                    </div>
                    <span className="funnel-count">{stage.count}</span>
                    <span className="funnel-drop">{drop !== null ? `${drop}% pasa` : ''}</span>
                  </div>
                )
              })}
            </article>
          </section>

          {/* ── Rendimiento por especialidad ── */}
          <section className="panel specialty-panel">
            <div className="panel-header">
              <div>
                <h2>Rendimiento por especialidad</h2>
                <p className="muted">Citas generadas y tasa de conversion por especialidad</p>
              </div>
            </div>
            <div className="specialty-grid">
              {specialtyPerf.map((item) => (
                <div className="specialty-row" key={item.name}>
                  <span className="specialty-name">{item.name}</span>
                  <div className="specialty-track">
                    <div className="specialty-fill" style={{ width: `${(item.citas / maxSpecialty) * 100}%` }} />
                  </div>
                  <span className="specialty-count">{item.citas} citas</span>
                  <span className="specialty-conv">{item.conversion}%</span>
                </div>
              ))}
            </div>
          </section>

          {/* ── Proximas citas ── */}
          <section className="panel appointments-panel">
            <div className="panel-header">
              <div>
                <h2>Proximas citas</h2>
                <p className="muted">Agenda del dia · 18 de agosto</p>
              </div>
              <button className="text-button">Ver agenda completa →</button>
            </div>
            <div className="table-wrap">
              <table>
                <thead>
                  <tr>
                    <th>PACIENTE</th>
                    <th>ESPECIALIDAD</th>
                    <th>MEDICO</th>
                    <th>CANAL</th>
                    <th>HORA</th>
                    <th>ESTADO</th>
                    <th />
                  </tr>
                </thead>
                <tbody>
                  {appointments.map((appointment) => (
                    <tr key={appointment.patient}>
                      <td>
                        <div className="patient">
                          <div className="avatar table-avatar">{appointment.initials}</div>
                          <strong>{appointment.patient}</strong>
                        </div>
                      </td>
                      <td>{appointment.specialty}</td>
                      <td>{appointment.doctor}</td>
                      <td><span className="channel-tag">{appointment.channel}</span></td>
                      <td className="time">{appointment.time}</td>
                      <td>
                        <span className={`status ${appointment.status.toLowerCase()}`}>{appointment.status}</span>
                      </td>
                      <td>
                        <button className="more-button" aria-label={`Opciones para ${appointment.patient}`}>•••</button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>
        </div>
      </main>
    </div>
  )
}

export default App

