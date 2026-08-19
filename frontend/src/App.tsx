import { useState } from 'react'
import './App.css'

type Appointment = {
  patient: string
  specialty: string
  doctor: string
  time: string
  status: 'Confirmada' | 'Pendiente' | 'Cancelada'
  initials: string
}

const appointments: Appointment[] = [
  { patient: 'Valentina Rojas', specialty: 'Dermatologia', doctor: 'Dra. Lucia Mendez', time: '09:30', status: 'Confirmada', initials: 'VR' },
  { patient: 'Carlos Villanueva', specialty: 'Cardiologia', doctor: 'Dr. Mateo Silva', time: '10:15', status: 'Pendiente', initials: 'CV' },
  { patient: 'Ana Torres', specialty: 'Ginecologia', doctor: 'Dra. Sofia Paz', time: '11:00', status: 'Confirmada', initials: 'AT' },
  { patient: 'Jorge Quispe', specialty: 'Traumatologia', doctor: 'Dr. Raul Vargas', time: '11:45', status: 'Confirmada', initials: 'JQ' },
]

const navItems = [
  ['Resumen', '⌂'],
  ['Conversaciones', '◌'],
  ['Citas', '□'],
  ['Pacientes', '♙'],
]

function App() {
  const [activeNav, setActiveNav] = useState('Resumen')
  const [range, setRange] = useState('Ultimos 7 dias')

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark">A</div>
          <div><strong>annie</strong><span>ATENCIÓN INTELIGENTE</span></div>
        </div>
        <div className="workspace-label">ESPACIO DE TRABAJO</div>
        <nav>
          {navItems.map(([label, icon]) => (
            <button key={label} className={activeNav === label ? 'nav-item active' : 'nav-item'} onClick={() => setActiveNav(label)}>
              <span className="nav-icon">{icon}</span>{label}
              {label === 'Conversaciones' && <span className="nav-count">12</span>}
            </button>
          ))}
        </nav>
        <div className="sidebar-bottom">
          <button className="nav-item"><span className="nav-icon">⚙</span>Configuracion</button>
          <div className="profile"><div className="avatar small">AM</div><div><strong>Admin Medico</strong><span>Administrador</span></div><span className="dots">•••</span></div>
        </div>
      </aside>
      <main className="main-content">
        <header className="topbar"><div className="breadcrumb">Annie <span>/</span> {activeNav}</div><div className="top-actions"><button className="icon-button" aria-label="Notificaciones">♧<i /></button><div className="avatar">AM</div></div></header>
        <div className="content-wrap">
          <section className="welcome-row"><div><p className="eyebrow">MARTES, 18 DE AGOSTO DE 2026</p><h1>Buenos dias, Admin.</h1><p className="muted">Aqui tienes lo que esta pasando en tu clinica hoy.</p></div><button className="primary-button">+ Nueva cita</button></section>
          <section className="stats-grid">
            <article className="stat-card"><div className="stat-icon coral">◉</div><div><span>Citas de hoy</span><strong>24</strong><small className="positive">↑ 12.5% <em>vs. ayer</em></small></div></article>
            <article className="stat-card"><div className="stat-icon blue">◌</div><div><span>Conversaciones activas</span><strong>18</strong><small className="positive">↑ 8.2% <em>vs. ayer</em></small></div></article>
            <article className="stat-card"><div className="stat-icon yellow">↗</div><div><span>Tasa de conversion</span><strong>68.4%</strong><small className="positive">↑ 4.6% <em>vs. semana pasada</em></small></div></article>
            <article className="stat-card"><div className="stat-icon green">◒</div><div><span>Pacientes atendidos</span><strong>156</strong><small className="neutral">Este mes</small></div></article>
          </section>
          <section className="overview-grid"><article className="panel chart-panel"><div className="panel-header"><div><h2>Actividad de conversaciones</h2><p className="muted">Interacciones recibidas y citas generadas</p></div><select value={range} onChange={(event) => setRange(event.target.value)}><option>Ultimos 7 dias</option><option>Este mes</option><option>Ultimo trimestre</option></select></div><div className="chart"><div className="y-labels"><span>120</span><span>90</span><span>60</span><span>30</span><span>0</span></div><div className="chart-area"><div className="grid-lines"><i /><i /><i /><i /><i /></div><div className="bars">{[55, 72, 48, 82, 63, 94, 76].map((height, index) => <div className="bar-group" key={index}><div className="bar conversation" style={{ height: `${height}%` }} /><div className="bar appointment" style={{ height: `${height * .58}%` }} /><span>{['Lun', 'Mar', 'Mie', 'Jue', 'Vie', 'Sab', 'Hoy'][index]}</span></div>)}</div></div></div><div className="legend"><span><i className="legend-dot blue-dot" />Conversaciones</span><span><i className="legend-dot coral-dot" />Citas generadas</span></div></article><article className="panel attention-panel"><div className="panel-header"><div><h2>Requieren atencion</h2><p className="muted">Conversaciones pendientes</p></div><button className="text-button">Ver todas →</button></div><div className="attention-item"><div className="avatar peach">LM</div><div><strong>Lucia Martinez</strong><p>Solicita hablar con un especialista</p></div><span className="priority high">Alta</span></div><div className="attention-item"><div className="avatar lavender">RS</div><div><strong>Roberto Salinas</strong><p>Consulta sobre disponibilidad</p></div><span className="priority medium">Media</span></div><div className="attention-item"><div className="avatar mint">EC</div><div><strong>Elena Cabrera</strong><p>No pudo completar sus datos</p></div><span className="priority low">Baja</span></div></article></section>
          <section className="panel appointments-panel"><div className="panel-header"><div><h2>Proximas citas</h2><p className="muted">Agenda del dia · 18 de agosto</p></div><button className="text-button">Ver agenda completa →</button></div><div className="table-wrap"><table><thead><tr><th>PACIENTE</th><th>ESPECIALIDAD</th><th>MEDICO</th><th>HORA</th><th>ESTADO</th><th /></tr></thead><tbody>{appointments.map((appointment) => <tr key={appointment.patient}><td><div className="patient"><div className="avatar table-avatar">{appointment.initials}</div><strong>{appointment.patient}</strong></div></td><td>{appointment.specialty}</td><td>{appointment.doctor}</td><td className="time">{appointment.time}</td><td><span className={`status ${appointment.status.toLowerCase()}`}>{appointment.status}</span></td><td><button className="more-button" aria-label={`Opciones para ${appointment.patient}`}>•••</button></td></tr>)}</tbody></table></div></section>
        </div>
      </main>
    </div>
  )
}

export default App
