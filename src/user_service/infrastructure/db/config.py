from dataclasses import dataclass

#comments: Снова настройки подключения жестко прописаны в файле конфигурации. Так быть не должно, это не публичные данные
# Такие вещи необходмо читать из файла .env или переменных окружения
@dataclass
class DBConfig:
    host: str = "localhost"
    port: int = 5432
    database: str = "test"
    user: str = ""
    password: str = ""
    echo: bool = True

    @property
    def full_url(self) -> str:
        return f"postgresql+asyncpg://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"
