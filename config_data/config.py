from dataclasses import dataclass
from environs import Env

@dataclass
class TgBot:
    token: str
    admin_id: int
    password_for_table: str

@dataclass
class Config:
    tg_bot: TgBot


def load_config(path: str | None = None) -> Config:
    env = Env()
    env.read_env(path)

    return Config(tg_bot= TgBot(token=env('API_TOKEN'),admin_id=env('ADMIN_ID'), password_for_table=env('PASSWORD_FOR_TABLE')))