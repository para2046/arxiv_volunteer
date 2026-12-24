"""Topic filter: AI agent alignment / multi-agent & swarm alignment / collusion / agent safety."""
import re

AGENT = re.compile(r"\b(agent|agents|agentic|multi-?agent|swarms?|LLM societ|AI societ|society of (llm|agents)|"
                   r"autonomous (llm|ai|language)|computer[- ]use|web agents?|tool[- ]use|population of (llm|agents))", re.I)
SAFETY = re.compile(r"(\balign(ment|ing)\b|misalign|\bsafe\b|safety|collu|collud|decept|deceiv|scheming|schemer|sabotag|manipulati(ve|on attack)|"
                    r"jailbreak|attack|adversar|red[- ]?team|backdoor|poison|trojan|harm|risk|threat|secur|"
                    r"guardrail|oversight|monitor|steganograph|covert|secret|trust|malicious|rogue|"
                    r"misbehav|reward hack|specification gaming|power[- ]seeking|corrigib|sandbag|"
                    r"\bethic|moral|social dilemma|tragedy of the commons|"
                    r"prompt injection|memory injection|contagio|infectio|vulnerab|"
                    r"accountab|governance|honest|sycophan|persuasi|conformity)", re.I)
# Strong standalone signals (no agent word needed)
STRONG = re.compile(r"(collu(sion|de|ding|sive)|agents?\W.*steganograph|steganograph.*agent|secret collusion|swarm (alignment|intelligence safety)|"
                    r"multi-?agent (safety|alignment|risk|security)|agentic (misalignment|safety)|"
                    r"cooperative ai|scheming|alignment faking|sabotage evaluation)", re.I)


NEG = re.compile(r"(watermark|fingerprint|knowledge alignment|-as-judge|aligning progress)", re.I)


def match(text: str) -> bool:
    if NEG.search(text):
        return False
    return bool(STRONG.search(text)) or (bool(AGENT.search(text)) and bool(SAFETY.search(text)))
