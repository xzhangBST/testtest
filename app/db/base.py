from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings


def _build_connection_url() -> str:
    # Placeholder; adapt to actual Oracle / other driver
    return f"oracle+cx_oracle://{settings.db_user}:{settings.db_password}@{settings.db_host}:{settings.db_port}/?service_name={settings.db_name}"


engine = create_engine(_build_connection_url(), future=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, future=True)

