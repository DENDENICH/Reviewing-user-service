from sqlalchemy.ext.asyncio import AsyncSession

#comments: Было бы полезно вынести общие crud методы в этот базовый репозиторий
class SQLAlchemyRepo:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
