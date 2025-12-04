# HuggingFace Token Guide

## Do You Need a HuggingFace Token?

**Short answer: NO, not for this project!**

## Why No Token is Required

### FLAN-T5 is a Public Model

The default model (`google/flan-t5-small`) is **public** and doesn't require authentication. You can download and use it freely without any token.

### Automatic Cache Reuse

If you've downloaded FLAN-T5 (or any HuggingFace model) in another project, it's already cached in:

```
%USERPROFILE%\.cache\huggingface\  (Windows)
~/.cache/huggingface/               (Linux/Mac)
```

The code automatically **reuses the cached model** - no re-download needed! 🎉

## When Would You Need a Token?

You only need a HuggingFace token for:

### 1. **Gated Models** (Require Approval)
- Llama 2 / Llama 3
- Mistral (some variants)
- BLOOM (some variants)
- Falcon (some variants)

These require you to:
1. Accept their license on HuggingFace
2. Use a token for access

### 2. **Private Models**
- Models you or your organization created
- Models shared privately

### 3. **Higher Rate Limits**
- Faster downloads
- More concurrent requests

## How to Get a Token (If Needed)

### Step 1: Create HuggingFace Account
Go to [huggingface.co](https://huggingface.co) and sign up (free)

### Step 2: Generate Token
1. Go to [Settings > Access Tokens](https://huggingface.co/settings/tokens)
2. Click "New token"
3. Choose "Read" access (sufficient for downloading models)
4. Copy the token

### Step 3: Add to .env

```bash
# Uncomment and add your token
HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxx
```

## How the Code Uses the Token

The code automatically:

1. **Checks for token** in environment variable `HF_TOKEN`
2. **Uses it if available** when loading tokenizer and model
3. **Works without it** for public models like FLAN-T5
4. **Shows you which path it took** in the console output

```python
# From local_llm.py
hf_token = os.getenv("HF_TOKEN", None)  # None if not set

# Load with token if available
self.tokenizer = AutoTokenizer.from_pretrained(
    model_name,
    token=hf_token,  # None for public models = no problem!
    use_fast=True
)
```

## Console Output Examples

### Without Token (Public Model)
```
🤖 Loading local model: google/flan-t5-small
   Device: cpu
   This may take a moment on first run...
✅ Model loaded successfully (seq2seq)
   Loaded from cache or public access (no token needed)
```

### With Token (Gated Model)
```
🤖 Loading local model: meta-llama/Llama-2-7b-hf
   Device: cpu
   This may take a moment on first run...
✅ Model loaded successfully (causal)
   Used HuggingFace token for authentication
```

## Model Cache Location

Models are cached globally, so:

✅ **Download once, use everywhere** - All Python projects share the cache  
✅ **Saves disk space** - No duplicate downloads  
✅ **Faster startup** - Already loaded on subsequent runs  

### Check Your Cache

**Windows:**
```powershell
dir %USERPROFILE%\.cache\huggingface\hub
```

**Linux/Mac:**
```bash
ls ~/.cache/huggingface/hub/
```

You'll see folders like:
```
models--google--flan-t5-small/
models--google--flan-t5-base/
```

## FAQ

### Q: Will the model download every time I run?
**A:** No! Only on first run. Then it uses the cache.

### Q: Can I use the same cache from another project?
**A:** Yes! That's the point. All projects share `~/.cache/huggingface/`

### Q: How much disk space does FLAN-T5-small use?
**A:** About 80MB (very small!)

### Q: What if I delete the cache?
**A:** It will re-download on next run. The cache is in `.cache/`, not in the project folder.

### Q: Can I move the cache location?
**A:** Yes! Set `HF_HOME` environment variable:
```bash
export HF_HOME=/path/to/new/cache  # Linux/Mac
$env:HF_HOME="C:\path\to\new\cache"  # PowerShell
```

### Q: Does this work offline?
**A:** Yes! After first download, works completely offline (no internet needed).

## Best Practices

### For Learning/Development
❌ Don't bother with a token for FLAN-T5  
✅ Just run the code, it will work!

### For Production
❌ Don't commit tokens to git (already in .gitignore)  
✅ Use environment variables  
✅ Consider using a secrets manager

### For Gated Models
❌ Don't share your token publicly  
✅ Keep it in `.env` (not committed)  
✅ Use "Read" access tokens (not "Write")

## Security Notes

🔒 **Tokens are like passwords** - Don't share them!  
🔒 **`.env` is in .gitignore** - Won't be committed  
🔒 **Read-only tokens** - Sufficient for downloading models  
🔒 **Revoke if exposed** - Can regenerate at [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

## Summary

For this project with **FLAN-T5**:
- ✅ No token needed
- ✅ Automatic cache reuse
- ✅ Works offline after first download
- ✅ Just run and enjoy!

If you decide to use a **gated model** later:
- 🔑 Get a token from HuggingFace
- 🔑 Add to `.env` as `HF_TOKEN`
- 🔑 Keep it secret!

---

**Happy modeling! 🤖**
