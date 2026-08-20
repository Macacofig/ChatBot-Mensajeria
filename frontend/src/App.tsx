import { useEffect, useState } from 'react'
import './App.css'
import { SectionHeader } from './components/DashboardPrimitives'
import {
  mockActivity,
  mockAppointmentMetrics,
  mockMessageMetrics,
  mockOrigins,
  mockPriorities,
  type DashboardMetric,
} from './mocks/dashboardMock'
import { DoctorsPage } from './pages/DoctorsPage'
import { TreatmentsPage } from './pages/TreatmentsPage'

type Priority = 'baja' | 'media' | 'alta' | 'critica'
type NavItem = {
  label: string
  icon: string
}

const navItems: NavItem[] = [
  { label: 'Dashboard', icon: '🗒️' },
  { label: 'Tratamientos', icon: '🔎' },
  { label: 'Doctores', icon: '🩺' },
]

const priorityDefinitions: Array<[Priority, string]> = [
  ['baja', 'Consultas generales o información fácilmente disponible'],
  ['media', 'Usuarios con intención de contratar o agendar'],
  ['alta', 'Solicitudes que requieren intervención humana rápida'],
  ['critica', 'Posible emergencia, sigue el protocolo institucional'],
]

function MetricCard({ metric }: { metric: DashboardMetric }) {
  return (
    <article className="stat-card">
      <div className="stat-icon teal">✓</div>
      <div>
        <span>{metric.label}</span>
        <strong>{metric.value}</strong>
        <small>{metric.detail}</small>
      </div>
    </article>
  )
}

function Sidebar({ activeNav, onNavigate }: { activeNav: string; onNavigate: (item: NavItem) => void }) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-mark" />
        <div>
          <strong>Annie Atai</strong>
          <span>ATENCIÓN INTELIGENTE</span>
        </div>
      </div>

      <nav>
        {navItems.map((item) => (
          <button
            key={item.label}
            className={activeNav === item.label ? 'nav-item active' : 'nav-item'}
            onClick={() => onNavigate(item)}
          >
            <span className="nav-icon">{item.icon}</span>
            {item.label}
          </button>
        ))}
      </nav>

      <div className="sidebar-bottom">
        <div className="profile">
          <div className="avatar small">AM</div>
          <div>
            <strong>Admin Médico</strong>
            <span>Administrador</span>
          </div>
        </div>
      </div>
    </aside>
  )
}

function Topbar({ activeNav }: { activeNav: string }) {
  return (
    <header className="topbar">
      <div className="breadcrumb">
        Annie <span>/</span> {activeNav}
      </div>
      <div className="top-actions">
        <div className="avatar">AM</div>
      </div>
    </header>
  )
}

function Welcome({ today }: { today: string }) {
  return (
    <section className="welcome-row">
      <div>
        <p className="eyebrow">{today.toUpperCase()}</p>
        <h1>Panel administrativo</h1>
      </div>
      <span className="connection-status">
        <i /> Datos simulados temporalmente
      </span>
    </section>
  )
}

function MetricSection({ id, title, count, metrics }: { id: string; title: string; count: number; metrics: DashboardMetric[] }) {
  return (
    <section className="dashboard-section" id={id}>
      <div className="section-title">
        <h2>{title}</h2>
        <span>{count} indicadores</span>
      </div>
      <div className={title === 'Mensajería' ? 'stats-grid' : 'metric-grid'}>
        {metrics.map((metric) => <MetricCard key={metric.label} metric={metric} />)}
      </div>
    </section>
  )
}

function OriginsSection() {
  return (
    <article className="panel">
      <SectionHeader title="Origen de los contactos" description="Canales definidos por el proyecto" />
      <div className="coverage-list">
        {mockOrigins.map((source) => (
          <div className="coverage-row" key={source.name}>
            <span>{source.name}</span>
            <div className="origin-summary">
              <div className="origin-track">
                <div className="origin-fill" style={{ width: `${source.percentage}%` }} />
              </div>
              <strong>{source.percentage}%</strong>
            </div>
          </div>
        ))}
      </div>
    </article>
  )
}

function PrioritySection() {
  return (
    <article className="panel">
      <SectionHeader title="Priorización de oportunidades" description="Cuatro niveles institucionales de prioridad" />
      <div className="priority-list">
        {priorityDefinitions.map(([level, description], index) => (
          <div className="priority-row" key={level}>
            <span className={`priority ${level}`}>
              {level === 'critica' ? 'Crítica' : level[0].toUpperCase() + level.slice(1)}
            </span>
            <p>{description}</p>
            <strong>{mockPriorities[index].count}</strong>
          </div>
        ))}
      </div>
    </article>
  )
}

function CommercialSections() {
  return (
    <>
      <section className="overview-grid">
        <OriginsSection />
        <PrioritySection />
      </section>

    </>
  )
}

function ActivitySection({ range, onRangeChange }: { range: string; onRangeChange: (value: string) => void }) {
  const maxMessages = Math.max(...mockActivity.map((item) => item.messages))

  return (
    <section className="panel data-panel">
      <div className="panel-header">
        <div>
          <h2>Actividad</h2>
          <p className="muted">Datos simulados para maquetación · Últimos 7 días</p>
        </div>
        <select value={range} onChange={(event) => onRangeChange(event.target.value)}>
          <option>Últimos 7 días</option>
          <option>Este mes</option>
          <option>Último trimestre</option>
        </select>
      </div>
      <div className="mock-chart">
        {mockActivity.map((item) => (
          <div className="mock-bar-group" key={item.day}>
            <div className="mock-bars">
              <span className="mock-bar messages" style={{ height: `${(item.messages / maxMessages) * 100}%` }} />
              <span className="mock-bar appointments" style={{ height: `${(item.appointments / maxMessages) * 100}%` }} />
            </div>
            <small>{item.day}</small>
          </div>
        ))}
      </div>
    </section>
  )
}

function App() {
  const [activeNav, setActiveNav] = useState('Dashboard')
  const [range, setRange] = useState('Últimos 7 días')
  const [showScrollTop, setShowScrollTop] = useState(false)

  useEffect(() => {
    const handleScroll = () => {
      setShowScrollTop(window.scrollY > 480)
    }

    window.addEventListener('scroll', handleScroll, { passive: true })
    handleScroll()

    return () => window.removeEventListener('scroll', handleScroll)
  }, [])

  const navigateToSection = (item: NavItem) => {
    setActiveNav(item.label)
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  const today = new Intl.DateTimeFormat('es-CO', {
    weekday: 'long',
    day: 'numeric',
    month: 'long',
    year: 'numeric',
  }).format(new Date())

  return (
    <div className="app-shell">
      <Sidebar activeNav={activeNav} onNavigate={navigateToSection} />
      <main className="main-content">
        <Topbar activeNav={activeNav} />
        <div className="content-wrap">
          {activeNav === 'Dashboard' ? (
            <>
              <Welcome today={today} />
              <MetricSection id="mensajeria" title="Mensajería" count={mockMessageMetrics.length} metrics={mockMessageMetrics} />
              <MetricSection id="leads-citas" title="Citas" count={mockAppointmentMetrics.length} metrics={mockAppointmentMetrics} />
              <CommercialSections />
              <ActivitySection range={range} onRangeChange={setRange} />
            </>
          ) : activeNav === 'Tratamientos' ? (
            <TreatmentsPage />
          ) : (
            <DoctorsPage />
          )}
        </div>
        {showScrollTop && (
          <button
            type="button"
            className="scroll-top-button"
            aria-label="Volver al inicio"
            title="Volver al inicio"
            onClick={() => {
              setActiveNav('Dashboard')
              window.scrollTo({ top: 0, behavior: 'smooth' })
            }}
          >
            ↑
          </button>
        )}
      </main>
    </div>
  )
}

export default App
