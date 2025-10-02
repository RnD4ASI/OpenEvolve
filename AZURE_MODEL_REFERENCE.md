# Azure Model Deployment Mapping Reference

This document lists all accepted model keys for `AZURE_MODEL_DEPLOYMENTS` and `AZURE_EMBEDDING_DEPLOYMENTS` in the `.env` file.

---

## AZURE_MODEL_DEPLOYMENTS

### Chat/Completion Models (OpenAI)

These are the **model names** (keys) you can use in the JSON mapping. Map them to your Azure deployment names.

#### GPT-4.1 Series (Recommended)

| Model Key | Description | Cost (per M tokens) |
|-----------|-------------|---------------------|
| `gpt-4.1` | GPT-4.1 base model | $2.00 / $8.00 |
| `gpt-4.1-2025-04-14` | GPT-4.1 with version | $2.00 / $8.00 |
| `gpt-4.1-mini` | GPT-4.1 mini (faster, cheaper) | $0.40 / $1.60 |
| `gpt-4.1-mini-2025-04-14` | GPT-4.1 mini with version | $0.40 / $1.60 |
| `gpt-4.1-nano` | GPT-4.1 nano (fastest, cheapest) | $0.10 / $1.40 |
| `gpt-4.1-nano-2025-04-14` | GPT-4.1 nano with version | $0.10 / $1.40 |

#### GPT-4o Series

| Model Key | Description | Cost (per M tokens) |
|-----------|-------------|---------------------|
| `gpt-4o-mini` | GPT-4o mini | $0.15 / $0.60 |
| `gpt-4o-mini-2024-07-18` | GPT-4o mini with version | $0.15 / $0.60 |
| `gpt-4o-2024-08-06` | GPT-4o with version | $2.50 / $10.00 |

#### Reasoning Models (o-series)

| Model Key | Description | Cost (per M tokens) |
|-----------|-------------|---------------------|
| `o1-2024-12-17` | o1 reasoning model | $15.00 / $60.00 |
| `o3-mini` | o3 mini reasoning | $1.10 / $4.40 |
| `o3-mini-2025-01-31` | o3 mini with version | $1.10 / $4.40 |
| `o3-2025-04-16` | o3 reasoning model | $10.00 / $40.00 |
| `o4-mini` | o4 mini reasoning | $1.10 / $4.40 |
| `o4-mini-2025-04-16` | o4 mini with version | $1.10 / $4.40 |

#### GPT-5 Series (Future Models)

| Model Key | Description | Cost (per M tokens) |
|-----------|-------------|---------------------|
| `gpt-5` | GPT-5 base | $1.25 / $10.00 |
| `gpt-5-mini` | GPT-5 mini | $0.25 / $2.00 |
| `gpt-5-nano` | GPT-5 nano | $0.05 / $0.40 |

#### GPT-4.5 Series

| Model Key | Description | Cost (per M tokens) |
|-----------|-------------|---------------------|
| `gpt-4.5-preview-2025-02-27` | GPT-4.5 preview | $75.00 / $150.00 |

### Example Configuration

```bash
# In your .env file:
AZURE_MODEL_DEPLOYMENTS={
  "gpt-4.1": "my-gpt4-production",
  "gpt-4.1-mini": "my-gpt4-mini-dev",
  "gpt-4.1-nano": "my-gpt4-nano-fast",
  "o3-mini": "my-reasoning-o3",
  "gpt-4o-mini": "my-gpt4o-mini"
}
```

---

## AZURE_EMBEDDING_DEPLOYMENTS

### Embedding Models (OpenAI)

| Model Key | Description | Dimensions | Cost (per M tokens) |
|-----------|-------------|------------|---------------------|
| `text-embedding-3-small` | Small embedding model | 1536 | $0.02 |
| `text-embedding-3-large` | Large embedding model | 3072 | $0.13 |

### Example Configuration

```bash
# In your .env file:
AZURE_EMBEDDING_DEPLOYMENTS={
  "text-embedding-3-small": "my-embedding-small-prod",
  "text-embedding-3-large": "my-embedding-large-prod"
}
```

---

## Complete .env Example

Here's a complete example showing all commonly used models:

```bash
# ============================================
# AZURE MODEL DEPLOYMENTS
# ============================================

# Chat/Completion Models
AZURE_MODEL_DEPLOYMENTS={
  "gpt-4.1": "prod-gpt4-deployment",
  "gpt-4.1-mini": "prod-gpt4mini-deployment",
  "gpt-4.1-nano": "prod-gpt4nano-deployment",
  "gpt-4o-mini": "prod-gpt4omini-deployment",
  "o3-mini": "prod-reasoning-o3-deployment"
}

# Embedding Models
AZURE_EMBEDDING_DEPLOYMENTS={
  "text-embedding-3-small": "prod-embedding-small",
  "text-embedding-3-large": "prod-embedding-large"
}
```

---

## Usage in Code

### Chat/Completion Models

```python
from shinka.core import EvolutionConfig

# Use the model KEY (not deployment name)
evo_config = EvolutionConfig(
    llm_models=["gpt-4.1-mini"],  # Automatically maps to your deployment
    # The system will use "prod-gpt4mini-deployment" from your .env
)
```

### Embedding Models

```python
from shinka.llm import EmbeddingClient

# Use the model KEY (not deployment name)
client = EmbeddingClient(
    model_name="text-embedding-3-small"  # Maps to your deployment
)
```

---

## Important Notes

### Model Keys vs. Deployment Names

- **Model Key** (left side of mapping): Standard OpenAI model name you use in code
- **Deployment Name** (right side of mapping): Your custom Azure deployment name

Example:
```json
{
  "gpt-4.1-mini": "my-custom-deployment-name-v2"
}
```
- Code uses: `"gpt-4.1-mini"`
- Azure uses: `"my-custom-deployment-name-v2"`

### If No Mapping Provided

If you don't set `AZURE_MODEL_DEPLOYMENTS`, the system uses the model key as the deployment name:

```python
# Without mapping:
llm_models=["gpt-4.1-mini"]
# System looks for Azure deployment named "gpt-4.1-mini"
```

This means your Azure deployments must have the exact OpenAI model names.

### Case Sensitivity

- Model keys are **case-sensitive**
- Use exact strings from the tables above
- `"gpt-4.1-mini"` ✅
- `"GPT-4.1-Mini"` ❌
- `"gpt-4.1mini"` ❌

### Backward Compatibility

The `azure-` prefix still works but is **optional**:

```python
# These are equivalent:
llm_models=["gpt-4.1-mini"]
llm_models=["azure-gpt-4.1-mini"]  # 'azure-' stripped automatically
```

---

## Finding Your Azure Deployment Names

### Via Azure Portal

1. Go to **Azure Portal** → **Azure OpenAI**
2. Select your resource
3. Click **Azure OpenAI Studio** (or "Go to Azure OpenAI Studio")
4. Click **Deployments** in left sidebar
5. Copy values from **Deployment name** column

### Via Azure CLI

```bash
az cognitiveservices account deployment list \
  --name your-openai-resource-name \
  --resource-group your-resource-group \
  --query "[].{Name:name, Model:properties.model.name}" \
  --output table
```

Output example:
```
Name                              Model
--------------------------------  ------------------
prod-gpt4-deployment             gpt-4.1
prod-gpt4mini-deployment         gpt-4.1-mini
prod-embedding-small             text-embedding-3-small
```

Use the **Name** column values in your `.env` mapping.

---

## Recommended Configurations

### Cost-Optimized (Development)

```bash
AZURE_MODEL_DEPLOYMENTS={
  "gpt-4.1-nano": "dev-nano",
  "gpt-4o-mini": "dev-gpt4o-mini"
}
AZURE_EMBEDDING_DEPLOYMENTS={
  "text-embedding-3-small": "dev-embedding"
}
```

### Performance-Optimized (Production)

```bash
AZURE_MODEL_DEPLOYMENTS={
  "gpt-4.1": "prod-gpt4",
  "gpt-4.1-mini": "prod-gpt4mini",
  "o3-mini": "prod-reasoning"
}
AZURE_EMBEDDING_DEPLOYMENTS={
  "text-embedding-3-large": "prod-embedding-large"
}
```

### Balanced (General Use)

```bash
AZURE_MODEL_DEPLOYMENTS={
  "gpt-4.1-mini": "balanced-gpt4mini",
  "o3-mini": "balanced-reasoning"
}
AZURE_EMBEDDING_DEPLOYMENTS={
  "text-embedding-3-small": "balanced-embedding"
}
```

---

## Troubleshooting

### Error: "The API deployment for this resource does not exist"

**Cause:** Model key maps to non-existent deployment name

**Solution:**
1. Check your deployment names in Azure Portal
2. Update `.env` mapping to match actual deployment names
3. Verify JSON syntax is valid

### Error: "InvalidRequestError: model not found"

**Cause:** Using model key that's not in the accepted list

**Solution:**
- Use model keys from the tables above
- Check for typos (case-sensitive)
- Remove any spaces or special characters

### Cost Higher Than Expected

**Cause:** Using expensive model when cheaper alternative exists

**Solution:**
- For development: Use `gpt-4.1-nano` or `gpt-4o-mini`
- For production: Use `gpt-4.1-mini` instead of `gpt-4.1`
- For embeddings: Use `text-embedding-3-small` instead of `large`

---

## Model Selection Guide

### When to Use Each Model

| Use Case | Recommended Model | Why |
|----------|-------------------|-----|
| **Development/Testing** | `gpt-4.1-nano` | Cheapest, fastest iteration |
| **Production (Quality)** | `gpt-4.1` | Best quality/cost balance |
| **Production (Speed)** | `gpt-4.1-mini` | Fast, affordable |
| **Reasoning Tasks** | `o3-mini` | Best for math, logic problems |
| **Code Generation** | `gpt-4.1-mini` | Good at code, affordable |
| **Creative Writing** | `gpt-4.1` | Better creativity |
| **Embeddings (General)** | `text-embedding-3-small` | Good quality, low cost |
| **Embeddings (Precision)** | `text-embedding-3-large` | Higher accuracy, more dimensions |

---

## Reference Links

- [Azure OpenAI Models](https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/models)
- [OpenAI Pricing](https://openai.com/api/pricing/)
- [Azure OpenAI Pricing](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/)

---

**Last Updated:** Based on codebase as of implementation date

For the most current model availability, check the Azure OpenAI Service documentation.
