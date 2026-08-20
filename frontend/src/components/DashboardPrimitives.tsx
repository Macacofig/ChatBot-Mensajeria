export function EmptyState({ message = 'No hay datos disponibles.' }: { message?: string }) {
  return <span className="data-empty">{message}</span>
}

export function SectionHeader({ title, description }: { title: string; description: string }) {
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
