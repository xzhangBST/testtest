from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass
class ExtractedMetric:
    metric_name: str
    value: Optional[float]
    dimensions: Dict[str, Any]
    time_grain: Optional[str]
    filters: Dict[str, Any]


class MetricExtractor:
    """Extract candidate metrics and context from a sheet's CSV data."""

    def extract(self, sheet_csv: bytes) -> List[ExtractedMetric]:
        # TODO: Parse CSV (e.g., via csv or pandas), inspect columns/rows
        # Placeholder implementation:
        return [
            ExtractedMetric(
                metric_name="placeholder_metric",
                value=1.0,
                dimensions={"dimension_example": "all"},
                time_grain="monthly",
                filters={"population": "All Members"},
            )
        ]

