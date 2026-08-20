import { useRef, useState, type ChangeEvent } from 'react'
import * as XLSX from 'xlsx'

export function ExcelImport<T>({
  onImport,
  description,
}: {
  onImport: (rows: T[]) => void
  description: string
}) {
  const inputRef = useRef<HTMLInputElement>(null)
  const [error, setError] = useState<string | null>(null)

  const handleFile = async (event: ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0]
    event.target.value = ''

    if (!file) {
      return
    }

    try {
      const buffer = await file.arrayBuffer()
      const workbook = XLSX.read(buffer, { type: 'array' })
      const firstSheet = workbook.Sheets[workbook.SheetNames[0]]
      const rows = XLSX.utils.sheet_to_json<T>(firstSheet, { defval: '' })

      if (rows.length === 0) {
        throw new Error('El Excel no contiene filas para importar.')
      }

      setError(null)
      onImport(rows)
    } catch (importError) {
      setError(importError instanceof Error ? importError.message : 'No se pudo leer el archivo.')
    }
  }

  return (
    <div className="excel-import">
      <input
        ref={inputRef}
        className="excel-input"
        type="file"
        accept=".xlsx,.xls"
        onChange={handleFile}
      />
      <button type="button" className="catalog-action" onClick={() => inputRef.current?.click()}>
        Importar Excel
      </button>
      <span className="excel-help">{description}</span>
      {error && <span className="excel-error">{error}</span>}
    </div>
  )
}
