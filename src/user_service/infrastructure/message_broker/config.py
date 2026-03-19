from dataclasses import dataclass

#comments: Снова конфиги определяются в файле
@dataclass(frozen=True)
class EventBusConfig:
    host: str = "localhost"
    port: int = 5672
    login: str = "admin"
    password: str = "admin"
