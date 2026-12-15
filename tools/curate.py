"""
Turns a handout's raw question pool into a study set that is easy to go through.

The pool (every sentence of the handout asked in every way) was far too long: the same fact came back
two or three times, many answers were whole clauses, and some prompts only made sense after the sentence
before them. This keeps every question that is a real, separate fact and sorts them into two levels:

  l = 1  key      the concepts the handout names: defined terms, headings, list items, acronyms, short lists.
                  About one per 70 words of handout, spread over every page, one per fact.
  l = 2  detail   everything else that is a separate fact (why / how / numbers / figure readings).

The app shows the key questions first and lets you add the details, so nothing from the handout is lost.
What is dropped is only repeats and prompts that cannot be understood on their own.

Nothing here adds text from outside the handout: a question keeps its own answer and evidence sentence.
"""
import re
from functools import lru_cache

PRIORITY = {'Computer Graphics Programming': 40}  # subjects to cover more closely: words per key question (maths and code need every term)
# Questions picked by hand as key whatever their score: a piece of the prompt is enough to find each one.
PROMOTE = ['refer to images applied to surfaces', 'commonly used illumination models', 'formula for vector addition',
           'formula gives the length', 'refers to a location in space, specified relative']
WORDS_PER_KEY = 85      # one key question for about this many words of a section of the handout

ARTICLE = re.compile(r'^(a|an|the) ')

# A prompt that only makes sense after the sentence before it.
LOST = re.compile(
    r'^(in other words|in this way|in this case|in this type|to prevent such|as a result|for this reason|because of this|'
    r'such|these|those|this|that|likewise|similarly|thus|therefore|however|moreover|meanwhile)\b|'
    r'\b(such (access|associations|a )|the previous|the above|each of these|any of these)\b', re.I)
# Only a mild problem: kept as detail, never key.
FORMULA = re.compile(r'\bformula\b|[√=〈]|\bmatrix\b.*\bmultipl', re.I)
FIGURE = re.compile(r'\b(in|from|of|on) (the )?figure\b|\bfigure \d|\bthe figure\b|\bthe (diagram|chart|picture|screenshot)\b', re.I)
EXAMPLE = re.compile(r'\b(examples? of|for example|in the example|in this example|scenario|sample|compute|checked against)\b', re.I)
CONTEXT = re.compile(r'^(besides|aside from|also|instead|then|and|in addition|according to the handout|in step \d|how (is|are|does|do) )|\bthe handout\b', re.I)


def norm(text):
    return re.sub(r'[^a-z0-9]+', ' ', str(text).lower()).strip()


def stem(word):
    return re.sub(r's$', '', re.sub(r'ies$', 'y', word))


@lru_cache(maxsize=None)
def names(term):
    """The ways a term can be written: itself, what is in brackets, and without the brackets."""
    out = [term]
    inside = re.search(r'\(([^()]+)\)', term)
    if inside:
        out += [inside.group(1), re.sub(r'\s*\([^()]+\)', '', term)]
    return frozenset(stem(ARTICLE.sub('', norm(x))) for x in out if norm(x))


@lru_cache(maxsize=None)
def tokens(text):
    return frozenset(stem(w) for w in norm(text).split() if len(w) > 2)


def label_of(text):
    """The term a bullet leads with ("Term – definition" or "Term: ...")."""
    match = re.match(r'^(?P<t>[^–—:]{2,70}?)\s*(?:–|—|:|\s-\s)\s*(?P<d>.+)$', text)
    return match.group('t') if match and len(match.group('t').split()) <= 8 else None


def concepts_of(h):
    """What the handout itself names: headings, defined terms, list items, acronyms, table labels."""
    found = set()
    for b in h['blocks']:
        if b['t'] == 'h':
            found |= names(b['x'])
        elif b['t'] in ('b', 'p'):
            lead = label_of(b['x'])
            if lead:
                found |= names(lead)
            if b['t'] == 'b' and len(b['x'].split()) <= 8:
                found |= names(b['x'].strip(' .;,'))
        elif b['t'] == 't':
            for row in b['r']:
                if row and len(row[0].split()) <= 8:
                    found |= names(row[0])
            for cell in b['r'][0]:
                found |= names(cell)
    for short, full in (h.get('acr') or {}).items():
        found |= names(short) | names(full)
    for q in h['questions']:
        if q['k'] == 'term' and not q.get('w'):
            found |= names(q['a'])
        if q['k'] == 'enum':
            for item in q['a']:
                found |= names(item)
    return found


def tidy_prompt(q):
    """A description with no blank gets a lead-in, so it reads as a question."""
    if q['k'] == 'term' and not q.get('w') and '_____' not in q['q']:
        text = q['q'].strip()
        q['q'] = 'Name the term: ' + text[:1].upper() + text[1:]
    return q


def answer_words(q):
    return len(' '.join(q['a']).split()) if q['k'] == 'enum' else len(q['a'].split())


def same_source(a, b):
    """Two questions cut from the same sentence of the handout."""
    x, y = tokens(a.get('s', '')), tokens(b.get('s', ''))
    if min(len(x), len(y)) < 5:
        return False
    return len(x & y) / min(len(x), len(y)) >= 0.8


def same_prompt(a, b):
    x, y = tokens(a['q']), tokens(b['q'])
    return bool(x and y) and len(x & y) / len(x | y) >= 0.75


def inside(a, b, need):
    """Most of the shorter text's words are in the other one (a prompt with one more sentence still counts)."""
    x, y = tokens(a), tokens(b)
    return min(len(x), len(y)) >= 5 and len(x & y) / min(len(x), len(y)) >= need


def repeat(a, b):
    """The same fact asked twice: same answer and the same sentence behind it, however the prompt is worded."""
    if a['k'] != b['k']:
        return False
    if a['k'] == 'enum':
        x, y = {norm(i) for i in a['a']}, {norm(i) for i in b['a']}
        return len(x & y) / max(1, min(len(x), len(y))) >= 0.8
    if same_prompt(a, b):
        return True
    return bool(names(a['a']) & names(b['a'])) and (inside(a['q'], b['q'], 0.75) or same_source(a, b) or inside(a.get('s', ''), b.get('s', ''), 0.6))


def score(q, concepts):
    """How worth studying first. Higher is more key."""
    if q['k'] == 'enum':
        items, words = len(q['a']), answer_words(q)
        s = 9 if 2 <= items <= 7 and words <= 45 else 4 if items <= 9 and words <= 80 else 0
        if FIGURE.search(q['q']):  # a figure's layout, not the handout's own list
            s -= 5
        return s - (4 if q.get('img') else 0)
    words = answer_words(q)
    concept = bool(names(q['a']) & concepts)
    if not q.get('w'):
        s = 8 if not str(q.get('g', '')).startswith('add') else 7  # the handout's own "Term - definition" / blank sentence
    else:  # written question: a named concept, or a short fact to recall (a year, a number, a name)
        s = 5 if concept else 4 if words <= 4 and len(q['q'].split()) <= 24 else 1
    if concept:
        s += 2
    s += 2 if words <= 3 else 1 if words <= 6 else -2 if words > 8 else 0
    if words > 12:
        s -= 3
    if q.get('img'):
        s -= 4
    if FORMULA.search(q['q'] + ' ' + q['a']):
        s += 3
    if CONTEXT.search(q['q']):
        s -= 4
    if FIGURE.search(q['q']):
        s -= 5
    if EXAMPLE.search(q['q']):  # a worked example or sample product, not the idea itself
        s -= 3
    return s


def curate(h):
    """Drops repeats and prompts that cannot stand alone, rewrites bare descriptions, and sets q['l'] on what is left."""
    concepts = concepts_of(h)
    pool = []
    for q in h['questions']:
        if not str(q['q']).strip() or not (q['a'] if q['k'] == 'term' else len(q['a']) >= 2):
            continue
        if q['k'] == 'term' and LOST.search(q['q']):
            continue
        pool.append(tidy_prompt(q))
    for q in pool:
        q['_s'] = score(q, concepts)

    # repeats: the same fact asked twice (the best-worded one stays)
    kept = []
    for q in sorted(pool, key=lambda x: -x['_s']):
        if not any(repeat(q, o) for o in kept):
            kept.append(q)
    keep_ids = {id(q) for q in kept}
    pool = [q for q in pool if id(q) in keep_ids]

    # key questions: every section of the handout gets some, in proportion to its length, best ones first, one per fact
    sections = sections_of(h)
    per = next((v for k, v in PRIORITY.items() if h['subject'].startswith(k)), WORDS_PER_KEY)
    for q in pool:
        q['_sec'] = section_of(q, sections)
    chosen = []

    def room(q):
        for o in chosen:
            if o['k'] == q['k'] and (same_source(q, o) or similar(q, o) or (q['k'] == 'term' and names(q['a']) & names(o['a']))):
                return False
        return True

    order = {id(q): i for i, q in enumerate(pool)}
    for number, words in sections['words'].items():
        mine = sorted((q for q in pool if q['_sec'] == number), key=lambda x: (-x['_s'], order[id(x)]))
        want = round(words / per) if words >= 25 else 0
        taken = 0
        for q in mine:  # a short list the handout gives is always key; it does not use up the section's share
            if q['k'] == 'enum' and q['_s'] >= 9 and room(q):
                chosen.append(q)
        for q in mine:
            if q in chosen:
                continue
            if taken >= max(want, 1) or q['_s'] < (6 if taken >= 1 else 4):
                break
            if room(q):
                chosen.append(q)
                taken += 1
    key = {id(q) for q in chosen}
    key |= {id(q) for q in pool if any(p.lower() in q['q'].lower() for p in PROMOTE)}
    for q in pool:
        q['l'] = 1 if id(q) in key else 2
        del q['_s'], q['_sec']
    h['questions'] = pool
    return h


def squash(text):
    return re.sub(r'[^a-z0-9]', '', str(text).lower())


def similar(a, b):
    x, y = tokens(a['q']), tokens(b['q'])
    return bool(x and y) and len(x & y) / len(x | y) >= 0.5


def sections_of(h):
    """The handout cut at its headings: which block each one starts at, how many words each holds, and the squashed text per block."""
    blocks, starts, words, current = h['blocks'], [], {}, 0
    texts = []
    for i, b in enumerate(blocks):
        if b['t'] == 'h':
            current = i
            starts.append(i)
        text = b['x'] if b['t'] not in ('t',) else ' '.join(c for r in b['r'] for c in r)
        words[current] = words.get(current, 0) + (len(text.split()) if b['t'] != 'f' else 0)
        texts.append(squash(text) + ('' if b['t'] != 'f' else squash(b.get('c', ''))))
    return dict(starts=starts or [0], words=words or {0: 0}, texts=texts, blocks=blocks)


def section_of(q, sections):
    """Which section the question's sentence is in: found by its evidence text, else by its page."""
    blocks, texts = sections['blocks'], sections['texts']
    if q['k'] == 'enum':
        keys = [squash(x)[:30] for x in q['a']] + [squash(q.get('s', ''))[:30]]
    else:
        keys = [squash(q.get('s', ''))[:40]] + [squash(q['a'])[:30]]
    at = None
    for key in (k for k in keys if len(k) >= 8):
        near = [i for i, t in enumerate(texts) if key in t and abs(blocks[i].get('p', 1) - q['p']) <= 1]
        if near:
            at = near[0]
            break
    if at is None:
        at = next((i for i, b in enumerate(blocks) if b.get('p', 1) >= q['p']), 0)
    return max([s for s in sections['starts'] if s <= at], default=sections['starts'][0]) if sections['starts'][0] <= at else sections['starts'][0]


def curate_subject(handouts):
    """Repeats between the handouts of one subject, prelim to final: a fact asked again in a later handout is dropped,
    keeping the key question (else the handout's own wording, else the earlier handout's). Returns how many were dropped."""
    order = ['Prelim', 'Midterm', 'Prefinal', 'Final']
    index, enums, dropped = {}, [], 0

    def twin_of(q):
        pool = enums if q['k'] == 'enum' else [o for n in names(q['a']) for o in index.get(n, [])]
        return next((o for o in pool if not o.get('_gone') and repeat(q, o)), None)

    for h in sorted(handouts, key=lambda x: (order.index(x['term']) if x['term'] in order else 9, x['n'])):
        for q in h['questions']:
            twin = twin_of(q)
            if twin is not None:
                dropped += 1
                if not (q['l'] < twin['l'] or (q['l'] == twin['l'] and not q.get('w') and twin.get('w'))):
                    q['_gone'] = True
                    continue
                twin['_gone'] = True  # the new one is the better one
            if q['k'] == 'enum':
                enums.append(q)
            else:
                for n in names(q['a']):
                    index.setdefault(n, []).append(q)
    keyed = set()  # a term that is a key question in an earlier handout is only detail in a later one
    for h in sorted(handouts, key=lambda x: (order.index(x['term']) if x['term'] in order else 9, x['n'])):
        h['questions'] = [q for q in h['questions'] if not q.get('_gone')]
        for q in h['questions']:
            if q['l'] == 1 and q['k'] == 'term':
                if names(q['a']) & keyed:
                    q['l'] = 2
                else:
                    keyed |= names(q['a'])
    return dropped
