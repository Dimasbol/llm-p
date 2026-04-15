from app.repositories.chat_messages import ChatMessagesRepository
from app.services.openrouter_client import OpenRouterClient


class ChatUseCase:
    def __init__(
        self,
        chat_repo: ChatMessagesRepository,
        openrouter_client: OpenRouterClient,
    ) -> None:
        self._chat_repo = chat_repo
        self._openrouter_client = openrouter_client

    async def ask(
        self,
        user_id: int,
        prompt: str,
        system: str | None = None,
        max_history: int = 10,
        temperature: float = 0.7,
    ) -> str:
        messages: list[dict[str, str]] = []

        if system:
            messages.append({"role": "system", "content": system})

        history = await self._chat_repo.get_recent_by_user(user_id, max_history)
        for item in history:
            messages.append({"role": item.role, "content": item.content})

        messages.append({"role": "user", "content": prompt})

        await self._chat_repo.add_message(user_id=user_id, role="user", content=prompt)

        answer = await self._openrouter_client.chat(
            messages=messages,
            temperature=temperature,
        )

        await self._chat_repo.add_message(user_id=user_id, role="assistant", content=answer)

        return answer

    async def get_history(self, user_id: int, limit: int = 100):
        return await self._chat_repo.list_by_user(user_id=user_id, limit=limit)

    async def clear_history(self, user_id: int) -> int:
        return await self._chat_repo.delete_by_user(user_id=user_id)