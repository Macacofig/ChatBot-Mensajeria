import json
import google.generativeai as genai
from app.core.config import settings
from app.ai.prompts import SYSTEM_PROMPT_BASE
from app.ai.tools import get_medical_catalog, check_appointment_availability, escalate_to_human
from app.ai.state_manager import ConversationStateManager

genai.configure(api_key=settings.GEMINI_API_KEY.get_secret_value())

def get_configured_model():
    """Inicializa el modelo inyectando el catálogo y las herramientas."""
    catalogo_json = get_medical_catalog()
    prompt_final = SYSTEM_PROMPT_BASE.format(especialidades_json=catalogo_json)
    
    return genai.GenerativeModel(
        model_name="gemini-3.5-flash",
        system_instruction=prompt_final,
        tools=[check_appointment_availability, escalate_to_human]
    )

model = get_configured_model()

async def process_incoming_message(phone_number: str, text_message: str) -> str:
    """
    Orquestador principal. Gestiona la FSM y la comunicación con Gemini.
    """
    current_state = await ConversationStateManager.get_user_state(phone_number)
    
    if current_state["status"] == "HUMAN_HANDOFF":
        return None 

    contexto_estado = f"[SISTEMA: El estado actual del paciente es {current_state['status']}. Evalúa su siguiente mensaje y avanza el flujo de agendamiento.]\n"
    mensaje_final = contexto_estado + text_message
    
    try:
        chat = model.start_chat(enable_automatic_function_calling=True)
        respuesta = await chat.send_message_async(mensaje_final)
        respuesta_texto = respuesta.text
        
        if "ACCIÓN EJECUTADA: Conversación bloqueada" in respuesta_texto or "humano" in respuesta_texto.lower():
            current_state["status"] = "HUMAN_HANDOFF"
        elif current_state["status"] == "NEW":
            current_state["status"] = "UNDERSTANDING_NEED"
        elif "disponibilidad" in respuesta_texto.lower() or "10:00 AM" in respuesta_texto:
            current_state["status"] = "SELECTING_SCHEDULE"
            
        await ConversationStateManager.update_user_state(phone_number, current_state)
        
        return respuesta_texto

    except Exception as e:
        # Ante cualquier caída de la API, transicionamos a error de forma controlada
        current_state["status"] = "ERROR"
        await ConversationStateManager.update_user_state(phone_number, current_state)
        return "Disculpa, estamos experimentando intermitencias técnicas. Un asesor te atenderá en un momento."
