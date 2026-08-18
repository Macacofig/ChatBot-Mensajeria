import json
import redis.asyncio as redis
from app.core.config import settings

redis_client = redis.from_url(settings.REDIS_URI, decode_responses=True)

class ConversationStateManager:
    """
    Gestiona el estado temporal de la conversación en Redis.
    Evita bloqueos de I/O mediante operaciones asíncronas.
    """
    
    @staticmethod
    async def get_user_state(phone_number: str) -> dict:
        """Recupera el estado actual del paciente o inicializa uno nuevo."""
        key = f"chat_state:{phone_number}"
        data = await redis_client.get(key)
        
        if data:
            return json.loads(data)
            
        return {
            "status": "NEW",
            "intent": None,
            "specialty_name": None,
            "collected_data": {},
            "last_interaction": None
        }

    @staticmethod
    async def update_user_state(phone_number: str, state_data: dict, ttl_seconds: int = 86400):
        """
        Guarda el estado con un Time-To-Live (TTL). 
        Por defecto 86400 segundos (24 horas). Pasado este tiempo, 
        la FSM asume el estado ABANDONED.
        """
        key = f"chat_state:{phone_number}"
        await redis_client.setex(
            key,
            ttl_seconds,
            json.dumps(state_data)
        )
        
    @staticmethod
    async def clear_state(phone_number: str):
        """Limpia el estado de Redis (Ej. cuando la cita se completó o se derivó a un humano)."""
        key = f"chat_state:{phone_number}"
        await redis_client.delete(key)
