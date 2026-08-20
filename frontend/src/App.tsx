import { useEffect, useState } from 'react'
import './App.css'
import { EmptyState, SectionHeader } from './components/DashboardPrimitives'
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

const messageMetrics = [
  'Mensajes recibidos',
  'Mensajes pendientes',
  'Tiempo promedio de primera respuesta'
]

const appointmentMetrics = [
  'Citas solicitadas',
  'Citas confirmadas',
  'Citas canceladas'
]

const origins = [
  'Facebook orgánico',
  'Meta Ads',
  'Instagram orgánico/pagado',
  'WhatsApp directo',
]

const priorityDefinitions: Array<[Priority, string]> = [
  ['baja', 'Consultas generales o información fácilmente disponible'],
  ['media', 'Usuarios con intención de contratar o agendar'],
  ['alta', 'Solicitudes que requieren intervención humana rápida'],
  ['critica', 'Posible emergencia, sigue el protocolo institucional'],
]

function MetricCard({ label }: { label: string }) {
  return (
    <article className="stat-card unavailable-card">
      <div className="stat-icon muted-icon">—</div>
      <div>
        <span>{label}</span>
        <strong>
          <EmptyState message="No disponible" />
        </strong>
        <small>Requiere agregación en backend</small>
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
        <i /> Sin endpoint de analítica
      </span>
    </section>
  )
}

function MetricSection({ id, title, count, metrics }: { id: string; title: string; count: number; metrics: string[] }) {
  return (
    <section className="dashboard-section" id={id}>
      <div className="section-title">
        <h2>{title}</h2>
        <span>{count} indicadores</span>
      </div>
      <div className={title === 'Mensajería' ? 'stats-grid' : 'metric-grid'}>
        {metrics.map((label) => <MetricCard key={label} label={label} />)}
      </div>
    </section>
  )
}

function OriginsSection() {
  return (
    <article className="panel">
      <SectionHeader title="Origen de los contactos" description="Canales definidos por el proyecto" />
      <div className="coverage-list">
        {origins.map((source) => (
          <div className="coverage-row" key={source}>
            <span>{source}</span>
            <EmptyState message="Sin datos" />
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
        {priorityDefinitions.map(([level, description]) => (
          <div className="priority-row" key={level}>
            <span className={`priority ${level}`}>
              {level === 'critica' ? 'Crítica' : level[0].toUpperCase() + level.slice(1)}
            </span>
            <p>{description}</p>
            <EmptyState message="Sin datos" />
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
  return (
    <section className="panel data-panel">
      <div className="panel-header">
        <div>
          <h2>Actividad</h2>
          <p className="muted">La serie temporal se habilitará al existir un endpoint de analítica.</p>
        </div>
        <select value={range} onChange={(event) => onRangeChange(event.target.value)}>
          <option>Últimos 7 días</option>
          <option>Este mes</option>
          <option>Último trimestre</option>
        </select>
      </div>
      <div className="empty-chart">
        <EmptyState message="Sin serie temporal disponible" />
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
              <MetricSection id="mensajeria" title="Mensajería" count={4} metrics={messageMetrics} />
              <MetricSection id="leads-citas" title="Citas" count={3} metrics={appointmentMetrics} />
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
