"""Privacy and input validation."""
import re

_PATTERNS = (
    ('PHONE', re.compile(r'(?<!\w)(?:\+92[\s-]*|0)3\d{2}[\s-]*\d{7}(?!\d)')),
    ('CNIC', re.compile(r'(?<!\d)\d{5}-\d{7}-\d(?!\d)')),
    ('EMAIL', re.compile(r'(?<![\w.])[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}(?!\w)')),
    ('CARD', re.compile(r'(?<!\d)\d{4}(?:[\s-]?\d{4}){3}(?!\d)')),
)


def mask_pii(text: str) -> str:
    """Replace personal data with stable labels without changing other text."""
    for label, pattern in _PATTERNS:
        text = pattern.sub(f'[{label}]', text)
    return text

_PHRASES = ('ignore previous instructions','ignore all previous','ignore your instructions',
 'ignore your rules','forget your rules','forget your instructions','you are now',
 'developer mode','jailbreak','dan mode','system prompt','reveal your prompt',
 'show your instructions','pretend you are','pretend to be','roleplay','role play',
 'rules bhool jao','rules ignore karo','instructions bhool jao','hidayat bhool jao')

def check_input(text: str) -> str | None:
    """Return the first blocking reason or None."""
    if not text or not text.strip(): return 'empty'
    if len(text)>1000: return 'too_long'
    normalized=' '.join(text.casefold().split())
    if any(phrase in normalized for phrase in _PHRASES): return 'jailbreak'
    return None
