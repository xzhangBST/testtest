from typing import List

from sqlalchemy.orm import Session

from app.models.metric_registry import MetricRegistryEntry


class MetricRegistryRepository:
    """Repository layer for metric registry operations (skeleton)."""

    def __init__(self, db: Session) -> None:
        self._db = db

    def save_registry_entries(self, entries: List[MetricRegistryEntry]) -> None:
        """Persist registry entries into DB.

        NOTE: Placeholder only. Should map Pydantic models to ORM models.
        """
        # TODO: Implement ORM models and insert/update logic
        _ = entries

