from typing import List, Dict

from app.services.metric_parser.metric_extractor import ExtractedMetric


class OntologyMapper:
    """Map raw metrics to healthcare-aware semantic categories and domains."""

    def map_metrics(self, metrics: List[ExtractedMetric]) -> List[Dict]:
        mapped: List[Dict] = []

        for m in metrics:
            # TODO: Use real healthcare ontology / keyword rules
            category = "utilization"
            risk_direction = "higher_is_worse"
            clinical_domain = "general"

            mapped.append(
                {
                    "metric_name": m.metric_name,
                    "category": category,
                    "risk_direction": risk_direction,
                    "clinical_domain": clinical_domain,
                    "time_grain": m.time_grain,
                    "dimensions": m.dimensions,
                    "filters": m.filters,
                }
            )

        return mapped

