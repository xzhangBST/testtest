from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
    )

    # General
    environment: str = Field(default="dev")

    # Tableau
    tableau_server_url: str = Field(default="", env="TABLEAU_SERVER_URL")
    tableau_site_name: str = Field(default="", env="TABLEAU_SITE_NAME")
    tableau_token_name: str = Field(default="", env="TABLEAU_TOKEN_NAME")
    tableau_token_secret: str = Field(default="", env="TABLEAU_TOKEN_SECRET")

    # Database (Oracle or other)
    db_host: str = Field(default="", env="DB_HOST")
    db_port: int = Field(default=1521, env="DB_PORT")
    db_name: str = Field(default="", env="DB_NAME")
    db_user: str = Field(default="", env="DB_USER")
    db_password: str = Field(default="", env="DB_PASSWORD")

    # OCI Object Storage
    oci_tenancy_ocid: str = Field(default="", env="OCI_TENANCY_OCID")
    oci_user_ocid: str = Field(default="", env="OCI_USER_OCID")
    oci_fingerprint: str = Field(default="", env="OCI_FINGERPRINT")
    oci_private_key_path: str = Field(default="", env="OCI_PRIVATE_KEY_PATH")
    oci_region: str = Field(default="", env="OCI_REGION")
    oci_namespace: str = Field(default="", env="OCI_NAMESPACE")
    oci_bucket_name: str = Field(default="", env="OCI_BUCKET_NAME")

@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()

