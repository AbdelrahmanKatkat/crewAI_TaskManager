# Local LLM Setup Guide

## What Changed

The project has been updated to support **local LLMs** using HuggingFace Transformers! You no longer need OpenAI API keys to run this example.

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configuration

The project is already configured to use **FLAN-T5-small** (a fast, lightweight model) by default. The configuration is in `.env`:

```bash
LLM_PROVIDER=local
HF_MODEL_NAME=google/flan-t5-small
DEVICE=cpu
MAX_TOKENS=512
TEMPERATURE=0.7
```

### 3. Run the Application

```bash
python crewai_agents/main.py
```

On first run, the model will be downloaded automatically (~80MB for flan-t5-small).

## Configuration Options

### Model Selection

You can change the model in `.env`:

**Fast & Lightweight (Recommended for CPU):**
```bash
HF_MODEL_NAME=google/flan-t5-small  # ~80MB, fastest
```

**Balanced:**
```bash
HF_MODEL_NAME=google/flan-t5-base   # ~250MB, better quality
```

**High Quality (Requires more RAM):**
```bash
HF_MODEL_NAME=microsoft/phi-2       # ~5GB, best quality
```

### GPU Support

If you have a CUDA-capable GPU:

```bash
DEVICE=cuda
```

This will significantly speed up generation!

### Switch Back to OpenAI

If you want to use OpenAI instead:

1. Get an API key from https://platform.openai.com/api-keys
2. Update `.env`:

```bash
LLM_PROVIDER=openai
OPENAI_API_KEY=your_key_here
# OPENAI_MODEL_NAME=gpt-4  # Optional
```

## Technical Details

### Import Fix

The import has been fixed from:
```python
from crewai_tools import BaseTool  # ❌ Wrong
```

To:
```python
from crewai.tools import BaseTool   # ✅ Correct
```

### New Files

- `crewai_agents/local_llm.py` - Wrapper for HuggingFace models
- `.env` - Configuration file (local LLM by default)

### Modified Files

- `crewai_agents/tools.py` - Fixed BaseTool import
- `crewai_agents/agents.py` - Added LLM parameter support
- `crewai_agents/main.py` - Added LLM initialization
- `requirements.txt` - Added transformers and torch

## Troubleshooting

### Out of Memory

If you get OOM errors, try:
1. Use a smaller model (`google/flan-t5-small`)
2. Reduce `MAX_TOKENS` in `.env`
3. Close other applications

### Slow Generation

- **CPU**: FLAN-T5-small is optimized for CPU use
- **GPU**: Set `DEVICE=cuda` if you have NVIDIA GPU
- **Alternative**: Use OpenAI for faster results

### Model Download Issues

Models are downloaded from HuggingFace Hub. If download fails:
1. Check internet connection
2. Try a different model
3. Download manually using `transformers-cli`

## Performance Expectations

### FLAN-T5-Small (CPU)
- First time: ~1-2 minutes (download)
- Subsequent runs: ~30-60 seconds per agent
- RAM usage: ~500MB

### FLAN-T5-Base (CPU)
- First time: ~3-5 minutes (download)
- Subsequent runs: ~1-2 minutes per agent
- RAM usage: ~1GB

### With GPU (CUDA)
- 3-5x faster than CPU
- Minimal RAM impact

## Why Local LLMs?

✅ **Free** - No API costs  
✅ **Privacy** - Data stays on your machine  
✅ **Offline** - Works without internet (after first download)  
✅ **Learning** - Great for understanding LLM integration  

❌ **Slower** - Especially on CPU  
❌ **Lower Quality** - Small models have limitations  
❌ **Setup** - Need to install dependencies  

For production use, OpenAI is recommended. For learning and experimentation, local LLMs are perfect!
