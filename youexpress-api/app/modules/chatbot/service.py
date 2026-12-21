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

    def _build_colis_context(self, colis_id: int) -> str:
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
            f"- Ville de destination: {colis.ville_destination}\n"
            f"- Priorité: {colis.priorite}\n"
            f"- Zone ID: {colis.id_zone}\n"
            f"- Livreur ID: {colis.id_livreur or 'Non assigné'}\n"
            f"- Historique des statuts:\n{historique_text}"
        )

    async def ask(self, payload: ChatRequest) -> ChatResponse:
        if not settings.LLM_API_KEY:
            raise BusinessRuleException(
                "LLM_API_KEY is not configured. Please set it in the environment variables."
            )

        system_prompt = (
            "You are a helpful customer support assistant for YouExpress, a package delivery service in Morocco. "
            "Respond in the same language as the user's question in a clear, polite, and concise manner."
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

        try:
            async with httpx.AsyncClient(timeout=settings.LLM_TIMEOUT) as client:
                response = await client.post(settings.LLM_API_URL, headers=headers, json=body)
        except httpx.TimeoutException as exc:
            logger.error(f"Timeout LLM après {settings.LLM_TIMEOUT}s: {exc}")
            raise BusinessRuleException("The AI assistant service timed out. Please try again.")
        except httpx.RequestError as exc:
            logger.error(f"Erreur réseau LLM: {exc}")
            raise BusinessRuleException("Unable to reach the AI assistant service.")

        if response.status_code != 200:
            logger.error(f"Erreur LLM ({response.status_code}): {response.text}")
            raise BusinessRuleException("The AI assistant service is temporarily unavailable.")

        try:
            data = response.json()
            answer = data["choices"][0]["message"]["content"].strip()
        except (ValueError, KeyError, IndexError, TypeError) as exc:
            logger.error(f"Réponse LLM invalide: {exc} | Payload: {response.text}")
            raise BusinessRuleException("Received an invalid response from the AI assistant.")

        return ChatResponse(
            question=payload.question,
            answer=answer,
            colis_id=payload.colis_id,
        )