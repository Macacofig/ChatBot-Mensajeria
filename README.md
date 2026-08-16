
1. Definición de Estados de la Conversación
El estado de la conversación se almacenará temporalmente en Redis (para acceso rápido en memoria) y se persistirá en MySQL para el historial.
Cada mensaje entrante se evaluará en función de su estado actual.Estados Principales (Happy Path):NEW: Primera interacción del usuario.
El sistema registra el canal y el origen (orgánico/pagado).UNDERSTANDING_NEED: La IA evalúa el texto/audio para detectar la intención principal.
SPECIALTY_IDENTIFIED: Se ha mapeado la necesidad a una de las 10 áreas médicas.
INFORMATION_PROVIDED: Se le ha dado al paciente una respuesta breve y útil sobre el área.
APPOINTMENT_INTEREST: Se ha preguntado al paciente si desea agendar una cita.
Esperando confirmación (Sí/No).
COLLECTING_DATA: Recopilando información obligatoria (Nombre, Carnet/DNI, etc.) para crear la cita.
SELECTING_SCHEDULE: El sistema consulta el Appointment Module y presenta horarios.
El usuario elige.APPOINTMENT_CONFIRMATION: El Appointment Module bloquea el horario y confirma.
COMPLETED: Cita agendada exitosamente.
Flujo terminado.Estados de Excepción y Bloqueo:WAITING_FOR_USER: El bot hizo una pregunta y está esperando la respuesta.
HUMAN_HANDOFF: Bloqueo estricto. Se activa por reclamos, situaciones sensibles o consultas clínicas complejas que requieren un profesional.
El bot genera un resumen, notifica al personal y deja de responder automáticamente. 
ERROR: Falla en un servicio externo.
Para que la máquina de estados sea robusta, debemos ser estrictos con el manejo de respuestas en el backend.
Si el orquestador consulta la base de datos o la API de agendamiento y el recurso no existe o ya fue ocupado, el sistema debe exigir y capturar un error HTTP real (como un 404 o 409). 
Evitaremos por completo la mala práctica de que las APIs devuelvan un código 200 con un payload fallido que deje el recurso colgado o la pantalla cargando infinitamente.
Ante un error real, la IA transiciona a este estado y avisa amablemente al usuario.ABANDONED: El usuario dejó de responder tras un tiempo límite (ej. 24 horas). Se cierra el ciclo para analítica.


2. Diagrama de Transición de Estados (State Machine)

stateDiagram-v2
    [*] --> NEW: Mensaje Entrante
    
    NEW --> UNDERSTANDING_NEED: Analizar Intención
    
    UNDERSTANDING_NEED --> SPECIALTY_IDENTIFIED: Intención = Información Médica
    UNDERSTANDING_NEED --> HUMAN_HANDOFF: Intención = Reclamo/Emergencia
    UNDERSTANDING_NEED --> UNDERSTANDING_NEED: Ambigüedad (Pide aclaración)
    
    SPECIALTY_IDENTIFIED --> INFORMATION_PROVIDED: Enviar resumen breve
    
    INFORMATION_PROVIDED --> APPOINTMENT_INTEREST: Preguntar por cita
    
    APPOINTMENT_INTEREST --> COLLECTING_DATA: Usuario dice Sí
    APPOINTMENT_INTEREST --> COMPLETED: Usuario dice No (Fin)
    
    COLLECTING_DATA --> SELECTING_SCHEDULE: Datos completos
    COLLECTING_DATA --> COLLECTING_DATA: Faltan datos (Itera)
    
    SELECTING_SCHEDULE --> APPOINTMENT_CONFIRMATION: Horario elegido y disponible
    SELECTING_SCHEDULE --> SELECTING_SCHEDULE: Horario no disponible (Reintenta)
    
    APPOINTMENT_CONFIRMATION --> COMPLETED: Cita guardada en DB
    
    %% Excepciones globales
    state "Cualquier Estado" as AnyState
    AnyState --> HUMAN_HANDOFF: Detecta agresión, emergencia o solicitud humana
    AnyState --> ERROR: Caída de DB o API externa
    AnyState --> ABANDONED: Timeout (Ej. > 24h)
    
    HUMAN_HANDOFF --> [*]
    COMPLETED --> [*]
    ABANDONED --> [*]


3. Diagrama de Flujo Lógico (AI Orchestrator Pipeline)

sequenceDiagram
    participant P as Paciente
    participant W as Webhook (FastAPI)
    participant Q as RabbitMQ
    participant O as AI Orchestrator (Worker)
    participant M as Specialty/Appt Modules
    participant DB as MySQL/Redis

    P->>W: Mensaje de texto/audio
    W->>W: Autenticación & Validación de payload
    W->>DB: Guarda mensaje crudo y origen del lead
    W->>Q: Publica evento `incoming_message`
    W-->>P: Retorna HTTP 200 OK (Inmediato)
    
    Q->>O: Consume evento
    O->>DB: Obtiene Contexto y Estado Anterior (Redis)
    
    alt El estado actual es HUMAN_HANDOFF?
        O-->>Q: Ignorar mensaje (Derivado a humano)
    else Estado Activo
        alt Es Audio?
            O->>O: Servicio Speech-to-Text
        end
        
        O->>O: LLM extrae Intención
        
        alt Intención == Emergencia / Reclamo
            O->>DB: Cambia estado a HUMAN_HANDOFF
            O->>DB: Genera resumen para el CRM
            O->>P: "Te transfiero con un especialista..."
        else Intención == Consulta Médica
            O->>M: Consulta Módulo Especialidades
            M-->>O: Retorna Tratamientos
            O->>P: "Corresponde a Dermatología. Tratamos X. ¿Deseas cita?"
            O->>DB: Actualiza estado a APPOINTMENT_INTEREST
        end
    end


FLUJO PARA TRABAJO

- Crear el entorno virtual
python -m venv .venv
- Activarlo
.venv\Scripts\activate
- Instalar Dependencias
pip install -r requirements.txt

-> Asegurarse que python apunte al .venv

Ctrl + shit + p -> Python Select Interpreter

- Levantar Docker

docker compose up -d

- Revision de servicios

* MySQL
docker exec -it annie-mysql mysql -uannie -pannie_password -e "SELECT VERSION();"
-> Debe devolver una version

* Redis
docker exec -it annie-redis redis-cli ping
-> Debe devolver PONG

* RabbitMQ
http://localhost:15672
Usuario: annie
Contraseña: annie_password

* SQLALchemy
python test_db.py