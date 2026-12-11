import json
import os
import re
from typing import Any, Dict, List

from dotenv import load_dotenv
from openai import OpenAI

from prompts import FEW_SHOT_EXAMPLES, build_system_prompt, build_user_prompt
from schemas import GeneratedContent

load_dotenv()

DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_MODEL = "openai/gpt-oss-20b"


def get_client() -> OpenAI:
    """Initialize the OpenAI-compatible Groq client using environment variables."""
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY is missing. Please add your Groq API key to the .env file."
        )
    base_url = os.getenv("OPENAI_BASE_URL", DEFAULT_BASE_URL).strip() or DEFAULT_BASE_URL
    return OpenAI(api_key=api_key, base_url=base_url)


def _extract_json_object(raw_text: str) -> Dict[str, Any]:
    """Parse JSON safely even if the model wraps it in markdown fences or extra text."""
    cleaned = raw_text.strip()
    fence_match = re.search(r"```(?:json)?\s*(\{.*\})\s*```", cleaned, flags=re.DOTALL)
    if fence_match:
        cleaned = fence_match.group(1)
    else:
        brace_match = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
        if brace_match:
            cleaned = brace_match.group(0)
    return json.loads(cleaned)


def build_messages(
    content_type: str,
    brand_tone: str,
    topic: str,
    target_audience: str,
    extra_notes: str = "",
) -> List[Dict[str, str]]:
    """Assemble system prompt, few-shot examples, and user prompt messages."""
    system_prompt = build_system_prompt(content_type, brand_tone)
    few_shot = FEW_SHOT_EXAMPLES.get(content_type, [])
    user_prompt = build_user_prompt(
        content_type=content_type,
        brand_tone=brand_tone,
        topic=topic,
        target_audience=target_audience,
        extra_notes=extra_notes,
    )
    return [
        {"role": "system", "content": system_prompt},
        *few_shot,
        {"role": "user", "content": user_prompt},
    ]


def generate_marketing_content(
    content_type: str,
    brand_tone: str,
    topic: str,
    target_audience: str,
    extra_notes: str = "",
    temperature: float = 0.7,
) -> GeneratedContent:
    """Call the LLM with reusable templates and return validated structured JSON."""
    client = get_client()
    model_name = os.getenv("MODEL_NAME", DEFAULT_MODEL).strip() or DEFAULT_MODEL
    messages = build_messages(
        content_type=content_type,
        brand_tone=brand_tone,
        topic=topic,
        target_audience=target_audience,
        extra_notes=extra_notes,
    )

    response = client.chat.completions.create(
        model=model_name,
        messages=messages,
        temperature=temperature,
        response_format={"type": "json_object"},
    )
    raw_content = response.choices[0].message.content or ""
    parsed = _extract_json_object(raw_content)

    # Ensure requested metadata stays consistent if omitted by the model
    parsed.setdefault("content_type", content_type)
    parsed.setdefault("brand_tone", brand_tone)

    return GeneratedContent.model_validate(parsed)
