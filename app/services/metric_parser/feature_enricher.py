from typing import Dict, List


class FeatureEnricher:
    """Infer additional attributes such as unit_type, comparison_type, etc."""

    def enrich(self, mapped_metrics: List[Dict]) -> List[Dict]:
        enriched: List[Dict] = []

        for m in mapped_metrics:
            # TODO: Replace with real rules
            m.setdefault("unit_type", "percent")
            m.setdefault("comparison_type", "prior_12m")
            enriched.append(m)

        return enriched

