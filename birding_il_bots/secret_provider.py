import logging
import os

import google_crc32c
from google.cloud import secretmanager

LOG = logging.getLogger(__name__)

_client = secretmanager.SecretManagerServiceClient()

# Project (ID or number, required) and version (or alias) to read secrets from.
SECRET_MANAGER_PROJECT = os.getenv("SECRET_MANAGER_PROJECT")
SECRET_VERSION = os.getenv("SECRET_VERSION", "latest")


def get_current_version_of_text_secret(secret_name: str):

    if not SECRET_MANAGER_PROJECT:
        raise Exception("SECRET_MANAGER_PROJECT is not set")

    secret_path = f"projects/{SECRET_MANAGER_PROJECT}/secrets/{secret_name}/versions/{SECRET_VERSION}"

    result = None

    try:
        response = _client.access_secret_version(request={"name": secret_path})

        crc32c = google_crc32c.Checksum()
        crc32c.update(response.payload.data)

        if response.payload.data_crc32c == int(crc32c.hexdigest(), 16):
            result = response.payload.data.decode("UTF-8")
        else:
            LOG.error("CRC check on secret \"%s\" failed", secret_name)

    except:
        LOG.error("Error fetching secret \"%s\"", secret_name, exc_info=1)

    finally:
        if not result:
            raise Exception(f"No secret {secret_name} available")
        
    return result
