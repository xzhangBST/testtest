from typing import List

from app.core.config import settings
from app.services.storage import OCIStorageClient


class TableauWorkbookLoader:
    """Load Tableau workbooks/sheets and export sheet CSVs to OCI Object Storage.

    NOTE: Uses placeholder logic; wire up Tableau REST API / SDK in real implementation.
    """

    def __init__(self, storage_client: OCIStorageClient) -> None:
        self._storage = storage_client
        self._server_url = settings.tableau_server_url
        self._site_name = settings.tableau_site_name
        self._token_name = settings.tableau_token_name
        self._token_secret = settings.tableau_token_secret

        # TODO: Initialize actual Tableau client / session here (placeholder)

    def list_workbooks(self) -> List[dict]:
        """Return a list of available workbooks (placeholder)."""
        # TODO: Call Tableau REST API / SDK
        return []

    def export_sheet_csv_and_upload(self, workbook_id: str, sheet_name: str) -> str:
        """Export a sheet to CSV and upload to Object Storage.

        Returns:
            object_name (str): Path of the uploaded object in OCI.
        """
        # TODO: Call Tableau APIs to get CSV bytes for the sheet
        csv_bytes = b"placeholder,csv\n1,2\n"

        object_name = f"tableau_exports/{workbook_id}/{sheet_name}.csv"
        self._storage.upload_bytes(object_name=object_name, data=csv_bytes, content_type="text/csv")

        return object_name

