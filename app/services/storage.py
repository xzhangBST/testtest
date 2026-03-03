from pathlib import Path
from typing import BinaryIO

try:
    import oci  # type: ignore
except ImportError:  # pragma: no cover - runtime guard
    oci = None

from app.core.config import settings


class OCIStorageClient:
    """Thin wrapper around OCI Object Storage client.

    NOTE: This is a skeleton. Fill in authentication and error-handling logic.
    """

    def __init__(self) -> None:
        if oci is None:
            raise RuntimeError("oci SDK not installed. Add `oci` to requirements.")

        self._config = self._build_oci_config()
        self._client = self._create_object_storage_client()

        self._namespace = settings.oci_namespace
        self._bucket_name = settings.oci_bucket_name

    def _build_oci_config(self) -> dict:
        # Placeholder; adjust for your auth method (API key, instance principal, etc.)
        return {
            "user": settings.oci_user_ocid,
            "fingerprint": settings.oci_fingerprint,
            "tenancy": settings.oci_tenancy_ocid,
            "region": settings.oci_region,
            "key_file": settings.oci_private_key_path,
        }

    def _create_object_storage_client(self):
        # Placeholder; you may wish to inject signer instead of config
        return oci.object_storage.ObjectStorageClient(self._config)

    def upload_bytes(self, object_name: str, data: bytes, content_type: str = "text/csv") -> None:
        put_details = oci.object_storage.models.PutObjectDetails(
            content_type=content_type,
            content_length=len(data),
        )
        # NOTE: For real use, pass data as a stream; this is a simplified placeholder
        self._client.put_object(
            namespace_name=self._namespace,
            bucket_name=self._bucket_name,
            object_name=object_name,
            put_object_body=data,
            **put_details.__dict__,
        )

    def download_bytes(self, object_name: str) -> bytes:
        response = self._client.get_object(
            namespace_name=self._namespace,
            bucket_name=self._bucket_name,
            object_name=object_name,
        )
        return response.data.content

    def upload_file(self, object_name: str, file_obj: BinaryIO, content_type: str = "text/csv") -> None:
        data = file_obj.read()
        self.upload_bytes(object_name=object_name, data=data, content_type=content_type)


class LocalStorageClient:
    """Simple local filesystem storage for development/testing.

    Files are written under a base directory (default: ./local_storage).
    """

    def __init__(self, base_dir: Path | str | None = None) -> None:
        if base_dir is None:
            base_dir = Path("local_storage")
        self._base_dir = Path(base_dir)
        self._base_dir.mkdir(parents=True, exist_ok=True)

    def _resolve_path(self, object_name: str) -> Path:
        path = self._base_dir / object_name
        path.parent.mkdir(parents=True, exist_ok=True)
        return path

    def upload_bytes(self, object_name: str, data: bytes) -> None:
        path = self._resolve_path(object_name)
        path.write_bytes(data)

    def download_bytes(self, object_name: str) -> bytes:
        path = self._resolve_path(object_name)
        return path.read_bytes()

    def upload_file(self, object_name: str, file_obj: BinaryIO) -> None:
        data = file_obj.read()
        self.upload_bytes(object_name=object_name, data=data)


