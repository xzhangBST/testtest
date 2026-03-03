from typing import Dict, List


class RegistryBuilder:
    """Build registry draft records to be persisted to the Metric Registry DB."""

    def build_registry_records(self, enriched_metrics: List[Dict]) -> List[Dict]:
        records: List[Dict] = []

        for m in enriched_metrics:
            record = {
                "metric_id": None,  # to be assigned by DB or generation logic
                "metric_name": m.get("metric_name"),
                "category": m.get("category"),
                "unit_type": m.get("unit_type"),
                "grain": m.get("time_grain"),
                "risk_direction": m.get("risk_direction"),
                "clinical_domain": m.get("clinical_domain"),
                "comparison_type": m.get("comparison_type"),
                "auto_generated": True,
                "requires_review": True,
            }
            records.append(record)

        return records

