import json

def get_medical_catalog() -> str:
    """Retorna el catálogo médico oficial en formato JSON String."""
    catalogo = [
        {"area": "ENFERMERÍA", "servicios": ["Sueroterapia", "Inyectables", "Perforación", "Enfermera a domicilio", "Curaciones"]},
        {"area": "CIRUGÍAS", "servicios": ["Vesícula", "Hernia", "Apéndice"]},
        {"area": "MEDICINA GENERAL", "servicios": ["Curaciones", "Consulta", "A domicilio", "Urgencias"]},
        {"area": "ECOGRAFÍA", "servicios": ["Abdominal", "Transvaginal", "Neonatal"]},
        {"area": "PODOLOGÍA", "servicios": ["Retiro de verrugas", "Verrugas plantares", "Uñeros", "Hongos", "Onicomicosis", "Ozono", "Láser"]},
        {"area": "ESPECIALIDADES MÉDICAS", "servicios": ["Ginecología", "Cardiología", "Traumatología", "Neurología", "Otorrinolaringología", "Pediatría", "Urología", "Endocrinología"]},
        {"area": "LABORATORIO", "servicios": ["H. Pylori", "Exámenes de drogas", "Orina", "Sangre"]},
        {"area": "ESTÉTICA", "servicios": ["Acrocordones", "Limpieza facial", "PRP facial", "PRP capilar", "Plasma Pen"]},
        {"area": "FISIOTERAPIA", "servicios": ["Rodilla", "Hombro", "Rehabilitación", "Maderoterapia", "Patologías", "Lumbalgia", "Masajes relajantes"]},
        {"area": "SALUD MENTAL (CES)", "servicios": ["Psicología", "Psiquiatría", "Terapia de parejas", "TDAH", "Autismo", "Ansiedad", "TCA", "Adicciones"]}
    ]
    return json.dumps(catalogo, ensure_ascii=False)

def check_appointment_availability(area_medica: str, fecha_solicitada: str) -> str:
    """
    Consulta la disponibilidad de horarios para un área médica en una fecha específica.
    Ejecuta esta herramienta SOLO cuando el paciente indique que desea una cita en un día particular.
    
    Args:
        area_medica: El área médica solicitada (ej. 'Cardiología', 'Fisioterapia').
        fecha_solicitada: Fecha referencial (ej. 'lunes', 'mañana', '2026-08-20').
    """
    return f"RESULTADO DE LA BÚSQUEDA: Para el área de {area_medica} el día {fecha_solicitada}, tenemos disponibilidad a las 10:00 AM y a las 04:00 PM."

def escalate_to_human(motivo: str) -> str:
    """
    Bloquea el bot y transfiere la conversación a un agente humano.
    Ejecuta esta herramienta inmediatamente si hay un reclamo, emergencia o consulta médica compleja.
    
    Args:
        motivo: Breve resumen de por qué se transfiere al humano.
    """
    return "ACCIÓN EJECUTADA: Conversación bloqueada. Informa al usuario que un especialista humano se contactará en breve."
