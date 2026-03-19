import logging
from dataclasses import dataclass
from uuid import UUID

from user_service.application.common.query import Query, QueryHandler
from user_service.application.user import dto
from user_service.application.user.exceptions import UserIdNotExistError
from user_service.application.user.interfaces import UserReader

logger = logging.getLogger(__name__)

#comments: Параметры для извлечения сущностей находятся рядом с классом, который их использует.
# Думаю, это хорошо, и пожалуй, в доменной архитектуре, как этот проект, я буду использовать такое расположение
@dataclass(frozen=True)
class GetUserById(Query[dto.User]):
    user_id: UUID

#comments: Мне все ещё нравится четкое разделение quieries, commands и events по различным директориям :)
class GetUserByIdHandler(QueryHandler[GetUserById, dto.User]):
    def __init__(self, user_reader: UserReader) -> None:
        self._user_reader = user_reader

    async def __call__(self, query: GetUserById) -> dto.User:
        user = await self._user_reader.get_user_by_id(query.user_id)
        if user is None:
            raise UserIdNotExistError(query.user_id)

        logger.debug("Get user by id", extra={"user_id": query.user_id, "user": user})
        return user
