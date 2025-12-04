"""
LOCAL LLM WRAPPER FOR CREWAI
=============================

This module provides a wrapper to use local HuggingFace models with CrewAI.

WHY THIS FILE EXISTS:
--------------------
- CrewAI by default uses OpenAI
- We want to use local, free models
- This wrapper makes HuggingFace models compatible with CrewAI

HOW IT WORKS:
------------
1. Load a HuggingFace model (like FLAN-T5)
2. Wrap it to match LiteLLM/LangChain interface
3. CrewAI uses it like any other LLM

LEARNING NOTE:
-------------
This shows how to integrate custom LLMs into existing frameworks!
"""

import os
from typing import Optional, List, Any
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, AutoModelForCausalLM
import torch


class LocalLLM:
    """
    LOCAL LLM WRAPPER
    =================
    
    WHY THIS CLASS:
    - Makes HuggingFace models work with CrewAI
    - Handles tokenization and generation
    - Provides simple interface
    
    HOW IT WORKS:
    - Loads model from HuggingFace
    - Implements __call__ method for CrewAI
    - Returns generated text
    """
    
    def __init__(
        self,
        model_name: str = "google/flan-t5-small",
        device: str = "cpu",
        max_tokens: int = 512,
        temperature: float = 0.7
    ):
        """
        Initialize the local LLM.
        
        PARAMETERS:
        - model_name: HuggingFace model identifier
        - device: 'cpu' or 'cuda'
        - max_tokens: Maximum tokens to generate
        - temperature: Creativity level (0-1)
        """
        
        print(f"🤖 Loading local model: {model_name}")
        print(f"   Device: {device}")
        print(f"   This may take a moment on first run...")
        
        self.model_name = model_name
        self.device = device
        self.max_tokens = max_tokens
        self.temperature = temperature
        
        # Get HuggingFace token if available (for gated models)
        # Public models like FLAN-T5 don't need it
        hf_token = os.getenv("HF_TOKEN", None)
        
        # Load tokenizer
        # Use token if provided, otherwise None (works for public models)
        # Will use cached version if already downloaded!
        self.tokenizer = AutoTokenizer.from_pretrained(
            model_name,
            token=hf_token,
            use_fast=True
        )
        
        # Load model based on type
        # FLAN-T5 and similar are Seq2Seq models
        # GPT-style models are CausalLM
        # Will reuse from cache if already downloaded!
        try:
            self.model = AutoModelForSeq2SeqLM.from_pretrained(
                model_name,
                token=hf_token
            ).to(device)
            self.model_type = "seq2seq"
        except:
            self.model = AutoModelForCausalLM.from_pretrained(
                model_name,
                token=hf_token
            ).to(device)
            self.model_type = "causal"
        
        print(f"✅ Model loaded successfully ({self.model_type})")
        if hf_token:
            print(f"   Used HuggingFace token for authentication")
        else:
            print(f"   Loaded from cache or public access (no token needed)")
    
    def __call__(self, prompt: str, **kwargs) -> str:
        """
        Generate text from prompt.
        
        WHY __call__:
        - Makes the object callable like a function
        - CrewAI/LangChain expects this interface
        
        PARAMETERS:
        - prompt: The input text
        
        RETURNS:
        - Generated text response
        """
        return self.generate(prompt, **kwargs)
    
    def generate(self, prompt: str, **kwargs) -> str:
        """
        Generate response to prompt.
        
        HOW IT WORKS:
        1. Tokenize the input
        2. Generate tokens
        3. Decode back to text
        4. Return the result
        """
        
        # Tokenize input
        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
        inputs = {k: v.to(self.device) for k, v in inputs.items()}
        
        # Generate
        with torch.no_grad():
            if self.model_type == "seq2seq":
                outputs = self.model.generate(
                    **inputs,
                    max_new_tokens=self.max_tokens,
                    temperature=self.temperature,
                    do_sample=True if self.temperature > 0 else False,
                    top_p=0.9,
                    num_return_sequences=1
                )
            else:  # causal
                outputs = self.model.generate(
                    **inputs,
                    max_new_tokens=self.max_tokens,
                    temperature=self.temperature,
                    do_sample=True if self.temperature > 0 else False,
                    top_p=0.9,
                    num_return_sequences=1,
                    pad_token_id=self.tokenizer.eos_token_id
                )
        
        # Decode output
        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        # For causal models, remove the input prompt from output
        if self.model_type == "causal":
            response = response[len(prompt):].strip()
        
        return response
    
    # LangChain compatibility methods
    def invoke(self, prompt: str, **kwargs) -> str:
        """LangChain-style invoke method"""
        return self.generate(prompt, **kwargs)
    
    def predict(self, text: str, **kwargs) -> str:
        """LangChain-style predict method"""
        return self.generate(text, **kwargs)
    
    @property
    def model_name_property(self) -> str:
        """Return model name for compatibility"""
        return self.model_name


def create_local_llm(
    model_name: Optional[str] = None,
    device: Optional[str] = None,
    max_tokens: Optional[int] = None,
    temperature: Optional[float] = None
) -> LocalLLM:
    """
    Factory function to create LocalLLM from environment variables.
    
    WHY THIS FUNCTION:
    - Reads config from .env
    - Provides sensible defaults
    - Easy to use in main.py
    
    RETURNS:
    - Configured LocalLLM instance
    """
    
    # Load from environment with defaults
    model_name = model_name or os.getenv("HF_MODEL_NAME", "google/flan-t5-small")
    device = device or os.getenv("DEVICE", "cpu")
    max_tokens = max_tokens or int(os.getenv("MAX_TOKENS", "512"))
    temperature = temperature or float(os.getenv("TEMPERATURE", "0.7"))
    
    return LocalLLM(
        model_name=model_name,
        device=device,
        max_tokens=max_tokens,
        temperature=temperature
    )
