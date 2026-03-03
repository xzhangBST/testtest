from dataclasses import dataclass
from typing import Literal


SheetType = Literal["SUMMARY_TILE", "TREND_PANEL", "COST_BREAKDOWN", "AGGREGATE_STATS", "UNKNOWN"]


@dataclass
class SheetMetadata:
    workbook_id: str
    sheet_name: str
    sheet_type: SheetType


class SheetClassifier:
    """Classify sheets into high-level types based on naming patterns and columns."""

    def classify(self, workbook_id: str, sheet_name: str, columns: list[str]) -> SheetMetadata:
        # TODO: Implement real rules; this is a placeholder
        sheet_type: SheetType = "UNKNOWN"
        lowered = sheet_name.lower()
        if "trend" in lowered:
            sheet_type = "TREND_PANEL"
        elif "summary" in lowered:
            sheet_type = "SUMMARY_TILE"

        return SheetMetadata(
            workbook_id=workbook_id,
            sheet_name=sheet_name,
            sheet_type=sheet_type,
        )

