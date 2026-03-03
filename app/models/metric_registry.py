from typing import Optional

from pydantic import BaseModel


class MetricRegistryEntry(BaseModel):
    """Pydantic model representing a metric registry entry (lean governance schema)."""

    metric_id: Optional[str] = None
    metric_name: str
    category: Optional[str] = None
    unit_type: Optional[str] = None
    grain: Optional[str] = None
    risk_direction: Optional[str] = None
    clinical_domain: Optional[str] = None
    comparison_type: Optional[str] = None
    warning_threshold: Optional[float] = None
    critical_threshold: Optional[float] = None
    version: Optional[str] = None
    status: Optional[str] = None
    auto_generated: bool = True
    requires_review: bool = True

