"""
AWS Secrets Manager integration.
Retrieves database credentials and other sensitive configuration.
"""
import json
import logging
from typing import Dict, Any
import boto3
from botocore.exceptions import ClientError

from app.core.config import settings

logger = logging.getLogger(__name__)


class SecretsManager:
    """Manages secrets from AWS Secrets Manager."""

    def __init__(self):
        self.client = boto3.client('secretsmanager', region_name=settings.AWS_REGION)
        self._secrets_cache: Dict[str, Any] = {}

    def get_secret(self, secret_name: str) -> Dict[str, Any]:
        """
        Retrieve a secret from AWS Secrets Manager.

        Args:
            secret_name: Name of the secret to retrieve

        Returns:
            Dictionary containing the secret values

        Raises:
            ClientError: If the secret cannot be retrieved
        """
        # Check cache first
        if secret_name in self._secrets_cache:
            logger.info(f"Retrieved secret '{secret_name}' from cache")
            return self._secrets_cache[secret_name]

        try:
            logger.info(f"Retrieving secret '{secret_name}' from AWS Secrets Manager")
            response = self.client.get_secret_value(SecretId=secret_name)

            if 'SecretString' in response:
                secret = json.loads(response['SecretString'])
                self._secrets_cache[secret_name] = secret
                return secret
            else:
                raise ValueError(f"Secret '{secret_name}' does not contain SecretString")

        except ClientError as e:
            error_code = e.response['Error']['Code']
            logger.error(f"Error retrieving secret '{secret_name}': {error_code}")

            if error_code == 'DecryptionFailure':
                raise Exception(f"Failed to decrypt secret '{secret_name}'")
            elif error_code == 'InternalServiceError':
                raise Exception(f"Internal service error while retrieving '{secret_name}'")
            elif error_code == 'InvalidParameterException':
                raise Exception(f"Invalid parameter for secret '{secret_name}'")
            elif error_code == 'InvalidRequestException':
                raise Exception(f"Invalid request for secret '{secret_name}'")
            elif error_code == 'ResourceNotFoundException':
                raise Exception(f"Secret '{secret_name}' not found")
            else:
                raise e

    def get_database_credentials(self) -> Dict[str, Any]:
        """
        Retrieve database credentials from Secrets Manager.

        Returns:
            Dictionary with database connection parameters
        """
        try:
            secret = self.get_secret(settings.DB_SECRET_NAME)

            # Update settings with retrieved credentials
            settings.DB_HOST = secret.get('host')
            settings.DB_PORT = int(secret.get('port', 5432))
            settings.DB_USER = secret.get('username')
            settings.DB_PASSWORD = secret.get('password')
            settings.DB_NAME = secret.get('dbname')

            logger.info("Database credentials successfully retrieved")
            return secret

        except Exception as e:
            logger.error(f"Failed to retrieve database credentials: {str(e)}")
            raise


# Singleton instance
secrets_manager = SecretsManager()
