"""Azure OpenAI authentication and configuration utilities.

This module provides centralized utilities for Azure OpenAI integration:
- OAuth2 authentication via Azure AD client credentials
- Custom deployment name mapping
- Custom HTTP headers support
- Centralized .env configuration
"""

import os
import json
import logging
from typing import Optional, Dict, Callable
from pathlib import Path
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

# Load .env centrally
env_path = Path(__file__).parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)


def get_azure_token_provider() -> Optional[Callable[[], str]]:
    """
    Create Azure AD token provider using client credentials flow.

    This function creates a token provider that automatically handles token
    acquisition and refresh using Azure AD service principal credentials.

    Environment Variables Required:
        AZURE_TENANT_ID: Azure AD tenant ID
        AZURE_CLIENT_ID: Service principal application (client) ID
        AZURE_CLIENT_SECRET: Service principal client secret
        AZURE_SCOPE: OAuth2 scope (default: https://cognitiveservices.azure.com/.default)

    Returns:
        Callable that returns fresh access token, or None if OAuth2 not configured
    """
    try:
        from azure.identity import ClientSecretCredential
    except ImportError:
        logger.warning(
            "azure-identity library not installed. "
            "OAuth2 authentication unavailable. Install with: pip install azure-identity"
        )
        return None

    tenant_id = os.getenv("AZURE_TENANT_ID")
    client_id = os.getenv("AZURE_CLIENT_ID")
    client_secret = os.getenv("AZURE_CLIENT_SECRET")
    scope = os.getenv("AZURE_SCOPE", "https://cognitiveservices.azure.com/.default")

    # Only create token provider if all OAuth2 credentials are present
    if all([tenant_id, client_id, client_secret]):
        try:
            credential = ClientSecretCredential(
                tenant_id=tenant_id,
                client_id=client_id,
                client_secret=client_secret
            )
            # Return callable that fetches fresh token on each invocation
            # The OpenAI SDK will call this function to get tokens as needed
            return lambda: credential.get_token(scope).token
        except Exception as e:
            logger.error(f"Failed to create Azure AD credential: {e}")
            return None

    return None


def get_azure_deployment_name(model_name: str, is_embedding: bool = False) -> str:
    """
    Map OpenAI model name to Azure OpenAI deployment name.

    This allows you to use standard OpenAI model names in code while
    routing to custom-named Azure deployments.

    Args:
        model_name: OpenAI model name (e.g., "gpt-4.1", "text-embedding-3-small")
        is_embedding: True for embedding models, False for chat/completion models

    Environment Variables:
        AZURE_MODEL_DEPLOYMENTS: JSON mapping for chat models
            Example: {"gpt-4.1": "prod-gpt4-v2", "o3-mini": "reasoning-mini"}
        AZURE_EMBEDDING_DEPLOYMENTS: JSON mapping for embedding models
            Example: {"text-embedding-3-small": "embedding-prod"}

    Returns:
        Azure deployment name (from mapping) or original model_name if not mapped
    """
    env_var = "AZURE_EMBEDDING_DEPLOYMENTS" if is_embedding else "AZURE_MODEL_DEPLOYMENTS"
    mapping_str = os.getenv(env_var, "{}")

    if not mapping_str or mapping_str == "{}":
        # No mapping configured, use model name as deployment name
        return model_name

    try:
        deployment_map = json.loads(mapping_str)
        mapped_name = deployment_map.get(model_name, model_name)

        if mapped_name != model_name:
            logger.debug(f"Mapped model '{model_name}' to deployment '{mapped_name}'")

        return mapped_name
    except json.JSONDecodeError as e:
        logger.warning(
            f"Failed to parse {env_var} as JSON: {e}. "
            f"Using model name '{model_name}' as deployment name."
        )
        return model_name


def parse_azure_custom_headers() -> Optional[Dict[str, str]]:
    """
    Parse custom HTTP headers from environment variable.

    Allows adding custom headers to Azure OpenAI API requests,
    useful for API management, routing, or compliance requirements.

    Environment Variable:
        AZURE_CUSTOM_HEADERS: JSON object with header key-value pairs
            Example: {"X-API-Key": "value", "X-Custom-Header": "another"}

    Returns:
        Dictionary of headers, or None if not configured or invalid JSON
    """
    headers_str = os.getenv("AZURE_CUSTOM_HEADERS", "")

    if not headers_str:
        return None

    try:
        headers = json.loads(headers_str)
        if not isinstance(headers, dict):
            logger.warning("AZURE_CUSTOM_HEADERS must be a JSON object")
            return None

        logger.debug(f"Loaded {len(headers)} custom headers from AZURE_CUSTOM_HEADERS")
        return headers
    except json.JSONDecodeError as e:
        logger.warning(f"Failed to parse AZURE_CUSTOM_HEADERS as JSON: {e}")
        return None
