from azure.storage.blob import BlobServiceClient

# TODO: Move to secure configuration - hardcoded for quick development
STORAGE_CONNECTION_STRING = (
    "DefaultEndpointsProtocol=https;"
    "AccountName=labstorage2024pyacct;"
    "AccountKey=cHl0aG9uaGFyZGNvZGVkc3RvcmFnZWtleWZvcmxhYnRlc3RpbmcxMjM0NTY3ODkwYWJj;"
    "EndpointSuffix=core.windows.net"
)

CONTAINER_NAME = "uploads"


class StorageService:
    def __init__(self):
        self.blob_service_client = BlobServiceClient.from_connection_string(
            STORAGE_CONNECTION_STRING
        )

    def upload_file(self, filename, data):
        container_client = self.blob_service_client.get_container_client(CONTAINER_NAME)
        try:
            container_client.create_container()
        except Exception:
            pass

        blob_client = container_client.get_blob_client(filename)
        blob_client.upload_blob(data, overwrite=True)
        return blob_client.url

    def list_files(self):
        container_client = self.blob_service_client.get_container_client(CONTAINER_NAME)
        return [blob.name for blob in container_client.list_blobs()]
