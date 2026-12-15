# Query processing (B+): strip conversational filler and expand with a small hand-built synonym list.
# Each change is a separate run so its effect can be evaluated on its own.
import re

# Phrases that describe the search, not the job. Longest first so "looking for" wins over shorter matches.
FILLER = [
    'i am looking for', 'looking for', 'searching for', 'in search of', 'seeking',
    'interested in', 'hoping to', 'wanting to', 'want to', 'would like', 'open to',
    'opportunity', 'position', 'role', 'job', 'jobs', 'work',
]

# Each group lists ways of saying the same thing. If the query has one, the others are added.
# Ambiguous abbreviations (PM, GCP, CS, TS) are left out on purpose: they cause the keyword
# collisions we are trying to avoid.
SYNONYMS = [
    ['machine learning', 'ml'],
    ['artificial intelligence', 'ai'],
    ['natural language processing', 'nlp'],
    ['software engineer', 'swe', 'software developer'],
    ['frontend', 'front end'],
    ['backend', 'back end'],
    ['javascript', 'js'],
    ['postgres', 'postgresql'],
    ['kubernetes', 'k8s'],
    ['aws', 'amazon web services'],
    ['site reliability engineer', 'sre'],
    ['devops', 'dev ops'],
    ['user experience', 'ux'],
    ['user interface', 'ui'],
    ['security operations center', 'soc'],
    ['fp&a', 'financial planning and analysis'],
    ['registered nurse', 'rn'],
    ['intensive care unit', 'icu'],
    ['certified public accountant', 'cpa'],
    ['sales development representative', 'sdr'],
    ['human resources', 'hr'],
    ['computer aided design', 'cad'],
]


def _pat(term):
    return re.compile(r'(?<![a-z0-9])' + re.escape(term) + r'(?![a-z0-9])')


_FILLER = [_pat(f) for f in sorted(FILLER, key=len, reverse=True)]
_SYN = [[(t, _pat(t)) for t in g] for g in SYNONYMS]


def strip_filler(text):
    t = text.lower()
    for p in _FILLER:
        t = p.sub(' ', t)
    return re.sub(r'\s+', ' ', t).strip()


def expand_synonyms(text):
    t = text.lower()
    add = []
    for group in _SYN:
        if any(p.search(t) for _, p in group):
            add += [term for term, p in group if not p.search(t)]
    return t + (' ' + ' '.join(add) if add else '')


VARIANTS = {'raw': (False, False), 'strip': (True, False), 'syn': (False, True), 'strip+syn': (True, True)}


def process(text, variant='raw'):
    strip, syn = VARIANTS[variant]
    if strip:
        text = strip_filler(text)
    if syn:
        text = expand_synonyms(text)
    return text


if __name__ == '__main__':
    from queries import Q
    for q, d in Q.items():
        print(q, '|', process(d['text'], 'strip+syn'))
