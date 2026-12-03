"""Token pricing per model, in USD per million tokens.

Keep this in sync with Groq's pricing page. Prices change; if a model isn't
listed, cost estimation returns 0 and logs a warning.
"""
import logging

log = logging.getLogger(__name__)

PRICING = {
    # (input $/M tokens, output $/M tokens)
    "openai/gpt-oss-20b": (0.075, 0.30),
    "openai/gpt-oss-120b": (0.15, 0.60),
    "qwen/qwen3.8-27b": (0.80, 4.00),
}


def estimate_cost(model: str, input_tokens: int, output_tokens: int) -> float:
    if model not in PRICING:
        log.warning("No pricing info for %s, cost will be reported as 0", model)
        return 0.0
    in_rate, out_rate = PRICING[model]
    return (input_tokens / 1_000_000) * in_rate + (output_tokens / 1_000_000) * out_rate    