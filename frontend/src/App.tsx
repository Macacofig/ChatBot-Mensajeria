import { useEffect, useState } from 'react'
import './App.css'

type Priority = 'baja' | 'media' | 'alta' | 'critica'
type DashboardData = { available: boolean; error?: string }
type NavItem = {
  label: string
  icon: string
  targetId: string
}

const navItems: NavItem[] = [
  { label: 'Dashboard', icon: '🗒️', targetId: 'mensajeria' },
  { label: 'Tratamientos', icon: '🔎', targetId: 'Citas' },
  { label: 'Doctores', icon: '🩺', targetId: 'especialidades' },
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

async function loadDashboardData(): Promise<DashboardData> {
  // El backend actual no expone una ruta de analítica global ni listados globales.
  return {
    available: false,
    error: 'El backend aún no expone un endpoint de analítica.',
  }
}

function EmptyState({ message = 'No hay datos disponibles.' }: { message?: string }) {
  return <span className="data-empty">{message}</span>
}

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

function SectionHeader({ title, description }: { title: string; description: string }) {
  return (
    <div className="panel-header">
      <div>
        <h2>{title}</h2>
        <p className="muted">{description}</p>
      </div>
      <span className="source-badge">Fuente no disponible</span>
    </div>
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
            {item.label === 'Mensajería' }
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

function DataWarning({ error }: { error?: string }) {
  return (
    <div className="data-warning" role="status">
      <strong>Datos no disponibles</strong>
      <span>
        {error ?? 'No se recibió información del backend.'} Las cifras no se han rellenado con valores simulados.
      </span>
    </div>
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
  const [data, setData] = useState<DashboardData>({ available: false })
  const [showScrollTop, setShowScrollTop] = useState(false)

  useEffect(() => {
    loadDashboardData().then(setData)
  }, [])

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
    document.getElementById(item.targetId)?.scrollIntoView({
      behavior: 'smooth',
      block: 'start',
    })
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
          <div id="resumen">
            <Welcome today={today} />
          </div>
          {!data.available && <DataWarning error={data.error} />}
          <MetricSection id="mensajeria" title="Mensajería" count={4} metrics={messageMetrics} />
          <MetricSection id="leads-citas" title="Citas" count={6} metrics={appointmentMetrics} />
          <CommercialSections />
          <ActivitySection range={range} onRangeChange={setRange} />
        </div>
        {showScrollTop && (
          <button
            type="button"
            className="scroll-top-button"
            aria-label="Volver al inicio"
            title="Volver al inicio"
            onClick={() => {
              setActiveNav('Dashboard')
              document.getElementById('mensajeria')?.scrollIntoView({
                behavior: 'smooth',
                block: 'start',
              })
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
