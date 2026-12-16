import httpx
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import BusinessRuleException, NotFoundException
from app.core.logging import logger
from app.modules.chatbot.schemas import ChatRequest, ChatResponse
from app.modules.colis.repository import ColisRepository


class ChatbotService:
    def __init__(self, db: Session):
        self.colis_repo = ColisRepository(db)

    def _build_colis_context(self, colis_id: int):
        colis = self.colis_repo.get_colis_by_id(colis_id)
        if not colis:
            raise NotFoundException(f"Colis {colis_id} introuvable.")

        historique_lines = [
            f"- {h.timestamp.strftime('%Y-%m-%d %H:%M')}: {h.ancien_statut or 'création'} -> {h.nouveau_statut}"
            for h in colis.historiques
        ]
        historique_text = "\n".join(historique_lines) if historique_lines else "Aucun historique."

        return (
            f"Informations réelles du colis #{colis.id}:\n"
            f"- Description: {colis.description}\n"
            f"- Poids: {colis.poids} kg\n"
            f"- Statut actuel: {colis.statut}\n"
            f"- Zone ID: {colis.id_zone}\n"
            f"- Livreur ID: {colis.id_livreur or 'Non assigné'}\n"
            f"- Historique des statuts:\n{historique_text}"
        )

    async def ask(self, payload: ChatRequest):
        if not settings.LLM_API_KEY:
            raise BusinessRuleException("LLM_API_KEY not configured. Please set it in the environment variables.")

        system_prompt = (
            "you are a helpful assistant for YouExpress, a package delivery service. "
            "Respond in a clear, polite and concise manner in English."
        )

        user_prompt = payload.question
        if payload.colis_id is not None:
            colis_context = self._build_colis_context(payload.colis_id)
            user_prompt = f"{colis_context}\n\nQuestion du client: {payload.question}"

        headers = {
            "Authorization": f"Bearer {settings.LLM_API_KEY}",
            "Content-Type": "application/json",
        }
        body = {
            "model": settings.LLM_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(settings.LLM_API_URL, headers=headers, json=body)

        if response.status_code != 200:
            logger.error(f"Erreur LLM ({response.status_code}): {response.text}")
            raise BusinessRuleException("The AI assistant service is temporarily unavailable.")

        data = response.json()
        answer = data["choices"][0]["message"]["content"].strip()

        return ChatResponse(
            question=payload.question,
            answer=answer,
            colis_id=payload.colis_id,
        )