#!/usr/bin/env python3
"""
StudyVault builder: gathers school HANDOUTS only (no activity, lab, task performance, quiz,
assignment, seatwork, checklist or worksheet), copies them into handouts/, and writes data/data.js.

Questions are cut from the handout's own sentences. Nothing is added from outside the file:
  term        - "Term - definition" / "Term is ..." statements (identification, and multiple choice
                when the same handout has 3 other terms to use as wrong choices)
  enumeration - a lead-in or heading followed by a list

Tables with ruled lines are rebuilt as tables for the reader (questions still come from the plain text).

Run:  python3 -m pip install pypdfium2 pdfplumber   then   python3 tools/build.py [source folder ...]
"""
import hashlib, json, os, re, shutil, sys, unicodedata

import pdfplumber
import pypdfium2 as pdfium

import questions_cgp
import questions_gd
import questions_itsm
import questions_ias
import questions_nt2
from reviewed import ADD, DROP, FIX, LISTS, PICTURE_TABLES, TITLES
from acronyms import GLOSSARY, ONLY
from figures import FIGURES
from curate import curate, curate_subject

WRITTEN = [questions_cgp, questions_gd, questions_itsm, questions_ias, questions_nt2]  # questions written by hand, sentence by sentence

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.expanduser('~')
DEFAULT_SOURCES = [os.path.join(HOME, 'Documents/Handouts/Information Technology/4th Year/1st Semester')]
EXCLUDED_SUBJECT = re.compile(r'euthenics', re.I)  # its files are dropped, including copies filed elsewhere

NOT_HANDOUT = re.compile(
    r'activit|laborator|\blab\b|task.?performance|performance|quiz|assignment|seatwork|checklist|worksheet|'
    r'homework|exercise|hands-on|_ans|\bans\b|answer|assessment.?task|FT-CRD|/extract/|/tp/', re.I)
STI = re.compile(r'Property of\s*STI|student\.feedback@sti', re.I)
MAX_PAGES = 60  # longer files are whole books, not handouts
TERMS = ['Prelim', 'Midterm', 'Prefinal', 'Final']
# Courses in exam order; a subject not listed here goes after these, alphabetically.
SUBJECT_ORDER = ['Information Assurance and Security', 'IT Service Management', 'Network Technology',
                 'Computer Graphics Programming', 'Game Development']


def subject_rank(subject):
    return next((i for i, s in enumerate(SUBJECT_ORDER) if subject.startswith(s)), len(SUBJECT_ORDER))
NO_TERM = 'No term folder'

# ------------------------------------------------------------------ gather

def term_of(part):
    p = part.strip().lower().rstrip('s')
    return {'prelim': 'Prelim', 'midterm': 'Midterm', 'prefinal': 'Prefinal', 'final': 'Final'}.get(p)


def clean_subject(name):
    return re.sub(r'\s*-\s*SY\d{4}-\w+\s*$', '', name).strip()


def classify(source, rel):
    parts = rel.split(os.sep)
    base = os.path.basename(source.rstrip('/'))
    if re.match(r'(1st|2nd) Semester$', base):  # a single semester folder
        year = os.path.basename(os.path.dirname(source.rstrip('/')))
        parts = ['Information Technology', year, base] + parts
    program, year = parts[0], parts[1]
    if year.lower() == 'random':
        year, sem, rest = 'Other Subjects', 'No semester folder', parts[2:]
    else:
        sem, rest = parts[2], parts[3:]
    subject = clean_subject(rest[0]) if len(rest) > 1 else 'General'
    term = next((term_of(p) for p in rest[1:-1] if term_of(p)), NO_TERM)
    return program, year, sem, subject, term


def digest_of(path):
    with open(path, 'rb') as fh:
        return hashlib.sha1(fh.read()).hexdigest()[:10]


def gather(sources):
    found, skipped = {}, []
    excluded = {digest_of(os.path.join(folder, name))
                for source in sources for folder, _, files in os.walk(source)
                if EXCLUDED_SUBJECT.search(os.path.relpath(folder, source)) for name in files}
    for source in sources:
        for folder, dirs, files in os.walk(source):
            dirs.sort()
            for name in sorted(files):
                path = os.path.join(folder, name)
                rel = os.path.relpath(path, source)
                if name == '.DS_Store' or NOT_HANDOUT.search('/' + rel):
                    continue
                with open(path, 'rb') as fh:
                    data = fh.read()
                if not data.startswith(b'%PDF'):
                    continue
                digest = hashlib.sha1(data).hexdigest()[:10]
                if digest in excluded:
                    continue
                generic = bool(re.search(r'_Handout_', name))
                # the same file filed twice: keep the copy with the descriptive name
                rank = (generic, rel)
                if digest not in found or rank < found[digest]['rank']:
                    found[digest] = dict(id=digest, path=path, source=source, rel=rel, name=name, rank=rank)
    out = []
    for item in found.values():
        doc = pdfium.PdfDocument(item['path'])
        if len(doc) > MAX_PAGES:
            skipped.append((item['rel'], 'book (%d pages)' % len(doc)))
            continue
        pages = [doc[i].get_textpage().get_text_bounded() for i in range(len(doc))]
        if not (any(STI.search(p) for p in pages) or re.search(r'handout', item['name'], re.I)):
            skipped.append((item['rel'], 'not a school handout'))
            continue
        item['pages'] = pages
        item['tables'] = tables_of(item['path'], doc)
        out.append(item)
    return out, skipped

# ------------------------------------------------------------------ tables

def cell_text(cell):
    out = ''
    for part in (cell or '').split('\n'):
        part = part.strip()
        if not part:
            continue
        out = out[:-1] + part if out.endswith('-') and re.match(r'[a-z]', part) else (out + ' ' + part).strip()
    return tidy(out)


def table_rows(raw):
    """Cells merged across columns come back as empty cells: drop them when every row then has the same width."""
    rows = [[cell_text(c) for c in r] for r in raw]
    rows = [r for r in rows if any(r)]
    filled = [[c for c in r if c] for r in rows]
    if filled and len({len(r) for r in filled}) == 1:
        rows = filled
    else:
        keep = [i for i in range(max(map(len, rows), default=0)) if any(i < len(r) and r[i] for r in rows)]
        rows = [[r[i] if i < len(r) else '' for i in keep] for r in rows]
    # one list printed in two halves side by side (header "A | B | A | B"): put the halves one after the other
    n = len(rows[0]) // 2 if rows else 0
    if n and len(rows[0]) == 2 * n and rows[0][:n] == rows[0][n:]:
        rows = [rows[0][:n]] + [r[:n] for r in rows[1:]] + [r[n:] for r in rows[1:] if any(r[n:])]
    return rows


def tables_of(path, doc):
    """{page number: [(text lines inside the table, rows, first line below it)]} for every ruled table of 2+ rows and 2+ columns."""
    found = {}
    with pdfplumber.open(path) as pdf:
        for number, page in enumerate(pdf.pages, 1):
            text_lines = None
            for table in page.find_tables():
                rows = table_rows(table.extract())
                if len(rows) < 2 or len(rows[0]) < 2:
                    continue
                x0, top, x1, bottom = table.bbox
                height = float(page.height)
                text = doc[number - 1].get_textpage().get_text_bounded(left=x0 - 1, bottom=height - bottom - 1, right=x1 + 1, top=height - top + 1)
                lines = [tidy(l) for l in text.replace('\r', '').split('\n')]
                if text_lines is None:
                    text_lines = sorted(page.extract_text_lines(), key=lambda l: l['top'])
                below = [tidy(l['text']) for l in text_lines if l['top'] >= bottom - 1 and l['x0'] < x1 and l['x1'] > x0]  # same column
                after = next((l for l in below if l and not HEADER.match(l)), '')
                found.setdefault(number, []).append(([l for l in lines if l and not HEADER.match(l)], rows, after))
    return found


def place_tables(page_lines, tables):
    """Take out the run of lines that came out of each table, and put the table where it sits on the page:
    before the first line below it (the PDF's text order sometimes puts a table elsewhere)."""
    def same(a, b):
        a, b = re.sub(r'\s+', '', a), re.sub(r'\s+', '', b)
        return bool(a and b) and (a.startswith(b[:30]) or b.startswith(a[:30]))
    for lines, rows, after in tables:
        want, n, best = set(lines), len(lines), None
        for start in range(len(page_lines)):
            end = start
            while end < len(page_lines) and isinstance(page_lines[end], str) and page_lines[end] in want:
                end += 1
            if end - start and (best is None or end - start > best[1] - best[0]):
                best = (start, end)
        if not best or best[1] - best[0] < max(2, 0.6 * n):
            print('table not placed (kept as text):', rows[0])
            continue
        del page_lines[best[0]:best[1]]
        at = next((i for i, l in enumerate(page_lines) if after and isinstance(l, str) and same(l, after)), best[0])
        page_lines.insert(at, dict(rows=rows))
    return page_lines

# ------------------------------------------------------------------ text -> blocks

HEADER = re.compile(
    r'^(?:[A-Z]{2,5}\s?\d{3,4}|\d{1,2}\s*Handout\s*\w+.*|.*Property of\s*STI.*|.*student\.feedback@sti.*|'
    r'Page\s*\d+\s*of\s*\d+|\d{1,3})$', re.I)
BULLET = re.compile(
    '^(?P<mark>[•▪■●◦➢➤✓✔❖◆\uf0b7\uf0a7\uf0d8\uf076\uf0fc\uf02d]|o(?=\\s+[A-Z“"(\'])|-(?=\\s)|\\*(?=\\s)|'
    r'\d{1,2}[.)](?=\s)|[a-z][.)](?=\s)|[A-H][.)](?=\s)|[ivx]{2,4}[.)](?=\s))\s*(?P<text>.*)$')
END = re.compile(r'[.?!:]["”\')\]]?$')


def level_of(mark):
    if mark in '•●➢➤❖◆\uf0b7\uf0d8\uf076-*':
        return 1
    if mark == 'o' or mark[0].isdigit():
        return 2
    if mark[0].isalpha():
        return 2
    return 3


def tidy(text):
    text = unicodedata.normalize('NFKC', text).replace('\ufffe', '-').replace('\x02', '-').replace('\u00ad', '')
    text = re.sub(r'[ \t\u00a0]+', ' ', text)
    return re.sub(r' ([,.;:)])(?=\s|$)', r'\1', text).strip()


def lines_of(pages, tables=None):
    for number, page in enumerate(pages, 1):
        lines = [l for l in (tidy(raw) for raw in page.replace('\r', '').split('\n')) if l and not HEADER.match(l)]
        if tables and number in tables:
            lines = place_tables(lines, tables[number])
        for line in lines:
            if isinstance(line, str) and re.match(r'^(references?|bibliography)\s*:?$', line, re.I):
                return
            yield number, line


def blocks_of(pages, tables=None):
    """Without tables: the blocks questions are cut from. With tables: what the reader shows."""
    lines = list(lines_of(pages, tables))
    blocks = []
    for i, (page, line) in enumerate(lines):
        if isinstance(line, dict):
            blocks.append(dict(t='t', l=0, r=line['rows'], p=page))
            continue
        match = BULLET.match(line)
        if match:
            blocks.append(dict(t='b', l=level_of(match.group('mark')), x=match.group('text').strip(), p=page))
            continue
        prev = blocks[-1] if blocks and blocks[-1]['t'] != 't' else None
        nxt = lines[i + 1][1] if i + 1 < len(lines) and isinstance(lines[i + 1][1], str) else ''
        if prev and prev['t'] == 'b' and not prev['x']:  # bullet mark on its own line
            prev['x'] = line
            continue
        prev_done = not prev or prev['t'] == 'h' or bool(END.search(prev['x'])) or prev.get('short')
        heading = (len(line) <= 70 and len(line.split()) <= 10 and not END.search(line.rstrip(')'))
                   and re.match(r'[A-Z0-9“"]', line) and not line.endswith((',', ';', '-', '–'))
                   and not re.search(r'\b(and|or|of|the|a|an|to|for|with|in|is|are)$', line)
                   and prev_done and (not nxt or BULLET.match(nxt) or re.match(r'[A-Z“"(]', nxt)))
        if heading:
            blocks.append(dict(t='h', l=0, x=line, p=page))
            continue
        starts_new = (not prev or prev['t'] == 'h'
                      or (END.search(prev['x']) and prev.get('short') and re.match(r'[A-Z“"(]', line))
                      or re.match(r'^[A-Z][\w/’\' -]{2,40}\s[–—]\s', line))
        if starts_new:
            blocks.append(dict(t='p', l=0, x=line, p=page))
        else:
            joiner = '' if prev['x'].endswith('-') and re.match(r'[a-z]', line) else ' '
            prev['x'] = (prev['x'] + joiner + line).strip()
        blocks[-1]['short'] = len(line) < 62
    out = []
    for block in blocks:
        block.pop('short', None)
        if block['t'] == 't':
            out.append(block)
            continue
        block['x'] = tidy(block['x'])
        if block['x']:
            out.append(block)
    return out

# ------------------------------------------------------------------ blocks -> questions

GENERIC = re.compile(
    r'^(examples?|for example|for instance|note|output|input|syntax|explanation|source|where|figure.*|table.*|step ?\d*|'
    r'question|answer|purpose|goals?|features?|uses?|usage|benefits?|advantages?|disadvantages?|characteristics|'
    r'definition|description|overview|introduction|summary|activities.*|key points?|result|code|format|references?|'
    r'tip|important|remember|conclusion|objectives?|strengths?|weaknesses|limitations?|types?|process|solution|scenario|'
    r'problem|situation|focus|role|function|importance|best for|used for|how it works|why it matters|real.?world.*)$', re.I)
VAGUE = re.compile(
    r'\b(this|these|that|those|it|its|they|their|there|he|she|we|you|each|some|many|most|one|ones|another|such|which|what|'
    r'when|if|following|other|others|several|both|all|however|here|also|thus|therefore|example|instead|although|because)\b', re.I)
VERBS = re.compile(r'\b(is|are|was|were|be|been|can|could|may|might|will|would|should|must|has|have|had|do|does|did)\b', re.I)
SEPARATED = re.compile(r'^(?P<term>[^–—:]{2,70}?)\s*(?:–|—|:|\s-\s)\s*(?P<def>.+)$')
STATED = re.compile(
    r'^(?:(?:A|An|The)\s)?(?P<term>[A-Z0-9][\w/’\'&.+ -]{1,55}?(?:\s?\([^()]{2,40}\))?)\s'
    r'(?P<def>(?:is|are|refers? to|pertains? to|involves|means|describes)\s.+)$')


# openings of ordinary sentences that otherwise look like "Term is ..."
NOT_A_TERM = re.compile(
    r'^(why|once|solution|companies|enterprises in|business organizations|multiple vms|data center physical|computing essentially)\b|'
    r'\b(primarily|simply|essentially)$', re.I)


def sentences(text):
    return [s for s in re.split(r'(?<=[.?!])\s+(?=[A-Z“"(])', text) if s]


def definition_text(text):
    parts = sentences(text)
    if not parts:
        return ''
    out = parts[0]
    for part in parts[1:]:
        if len(out.split()) >= 18 or len((out + ' ' + part).split()) > 60:
            break
        out += ' ' + part
    while out.rstrip().endswith(':'):  # a lead-in to a list is not part of the definition
        kept = sentences(out)[:-1]
        out = ' '.join(kept)
    return out


def good_term(term, words=7):
    term = term.strip(' .,"“”')
    return bool(term and re.match(r'[A-Z0-9“"(]', term) and len(term.split()) <= words and len(term) >= 2
                and not GENERIC.match(term) and not VAGUE.search(term) and not VERBS.search(term)
                and not re.search(r'[?!;=<>{}\[\]]|\.\s|^\d+$|\bet al\b|^(In|On|For|To|As|At|By|With|From|Using|Because|After|Before|During)\b', term))


def parse_term(text):
    """-> (term, definition) when the block itself states one."""
    match = SEPARATED.match(text)
    if match and good_term(match.group('term')):
        definition = definition_text(match.group('def').strip())
        if len(definition.split()) >= 5:
            return match.group('term').strip(' .,"“”'), definition
    match = STATED.match(text)
    if match and good_term(match.group('term'), 6):
        definition = definition_text(match.group('def').strip())
        if len(definition.split()) >= 7 and not definition.rstrip().endswith((':', '?')):
            return match.group('term').strip(), definition
    return None


def variants(term):
    names = [term]
    inside = re.search(r'\(([^()]+)\)', term)
    if inside:
        names += [inside.group(1), re.sub(r'\s*\([^()]+\)', '', term)]
    for name in list(names):
        if name.lower().endswith('ies'):
            names.append(name[:-3] + 'y')
        elif name.lower().endswith('s') and len(name) > 3:
            names.append(name[:-1])
        else:
            names.append(name + 's')
    return sorted({n.strip() for n in names if len(n.strip()) > 1}, key=len, reverse=True)


def mask(text, term):
    for name in variants(term):
        text = re.sub(r'(?<![A-Za-z0-9])' + re.escape(name) + r'(?![A-Za-z0-9])', '_____', text, flags=re.I)
    # "Virtual Private Cloud (VPC)" leaves "_____ (_____)"
    return re.sub(r'_____(?:\s*\(\s*_____\s*\)|\s+_____)+', '_____', text)


def norm(text):
    return re.sub(r'[^a-z0-9]+', ' ', text.lower()).strip()


def term_questions(blocks):
    out, seen, heading = [], set(), 0
    for i, block in enumerate(blocks):
        if block['t'] == 'h':
            heading = i
            continue
        parsed = parse_term(block['x'])
        if not parsed:
            continue
        term, definition = parsed
        term = re.sub(r'^(A|An|The)\s+(?=\S)', '', term)
        term = re.sub(r'^[Tt]erm\s+(?=\S)', '', term)
        term = re.sub(r'^(\w+) \1s$', r'\1', term)  # a heading run into its first sentence: "Backup Backups"
        if NOT_A_TERM.search(term) or term.count('(') != term.count(')'):
            continue
        term = term[:1].upper() + term[1:]
        key = norm(re.sub(r'\([^()]*\)', '', term))
        if not key or key in seen:
            continue
        prompt = mask(definition, term)
        if not prompt.startswith('_____') and re.match(r'(is|are|refers?|pertains?|involves|means|describes)\b', prompt):
            prompt = '_____ ' + prompt
        left = prompt.replace('_____', '').split()
        if len(left) < 5:
            continue
        seen.add(key)
        out.append(dict(k='term', a=term, q=prompt, s=block['x'], p=block['p'], g='%d.%d' % (heading, block['l'])))
    return out


def label_of(text):
    parsed = parse_term(text)
    if parsed:
        return parsed[0]
    match = SEPARATED.match(text)
    if match and good_term(match.group('term')):
        return match.group('term').strip(' .,')
    text = text.strip(' .;,')
    if text.endswith(':'):
        text = text[:-1]
    if re.match(r'(syntax|example|output|note)\b', text, re.I) or ':' in text:
        return None
    return text if 0 < len(text.split()) <= 10 and not text.endswith(('and', 'or', 'the', 'of')) else None


def enum_questions(blocks):
    out, seen = [], set()
    i, n = 0, len(blocks)
    while i < n:
        lead = blocks[i]
        if i + 1 >= n or blocks[i + 1]['t'] != 'b' or not (
                lead['t'] != 'b' or blocks[i + 1]['l'] > lead['l'] or lead['x'].endswith(':')):
            i += 1
            continue
        level = blocks[i + 1]['l']
        items, j = [], i + 1
        while j < n and blocks[j]['t'] == 'b' and blocks[j]['l'] >= level:
            if blocks[j]['l'] == level:
                items.append(blocks[j])
            j += 1
        i += 1
        labels = [label_of(item['x']) for item in items]
        if not (2 <= len(items) <= 12) or not all(labels) or len({norm(x) for x in labels}) != len(labels):
            continue
        if any(GENERIC.match(x) for x in labels):
            continue
        heading = next((b['x'] for b in reversed(blocks[:i]) if b['t'] == 'h'), '')
        prompt = ''
        if lead['t'] != 'h':
            last = sentences(lead['x'])[-1]
            if last.endswith(':') or re.search(r'following|types?|kinds?|categor|elements|components|stages|steps|phases|principles', last, re.I):
                if not any(norm(x) in norm(last) for x in labels) and len(last.split()) >= 3:
                    prompt = 'Enumerate: ' + last.rstrip(':') + '.' if not last.endswith('.') else 'Enumerate: ' + last
        if not prompt:
            title = lead['x'].rstrip(':') if lead['t'] == 'h' else heading.rstrip(':')
            if lead['t'] == 'b':
                name = label_of(lead['x'])
                title = name or title
            if not title or len(title.split()) > 9 or re.search(r'[.?!]\s', title) or GENERIC.match(title) or any(norm(x) == norm(title) for x in labels):
                continue
            prompt = 'Enumerate the %d items the handout lists under “%s”.' % (len(labels), title)
        key = tuple(sorted(norm(x) for x in labels))
        if key in seen:
            continue
        seen.add(key)
        source = ' '.join([lead['x']] + ['• ' + item['x'] for item in items])
        out.append(dict(k='enum', a=labels, q=prompt, s=source[:900], p=items[0]['p']))
    return out

# ------------------------------------------------------------------ hand corrections

def squash(text):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKC', text).lower())


def reviewed(hid, pages, auto):
    """Apply tools/reviewed.py. A handout that is not listed there keeps its automatic questions."""
    if hid not in LISTS:
        return auto
    texts = [squash(' '.join(line for _, line in lines_of([page]))) for page in pages]
    whole = squash(' '.join(line for _, line in lines_of(pages)))

    def check(text):
        for piece in text.split('_____'):
            if squash(piece) not in whole:
                sys.exit('reviewed.py: not in handout %s: %r' % (hid, piece))

    def page_of(needles):
        scores = [sum(squash(n)[:40] in t for n in needles) for t in texts]
        return scores.index(max(scores)) + 1

    terms = [q for q in auto if q['k'] == 'term']
    answers = {q['a'] for q in terms}
    for name in DROP.get(hid, []) + list(FIX.get(hid, {})):
        if name not in answers:
            sys.exit('reviewed.py: no such answer in handout %s: %r' % (hid, name))
    out = []
    for q in terms:
        if q['a'] in DROP.get(hid, []):
            continue
        change = FIX.get(hid, {}).get(q['a'])
        if change:
            q.update(change)
            check(q['a'])
            check(q['q'])
            q['s'] = change.get('s') or q['q'].replace('_____', q['a'])
        out.append(q)
    for answer, prompt in ADD.get(hid, []):
        check(answer)
        check(prompt)
        page = page_of([max(prompt.split('_____'), key=len)])
        out.append(dict(k='term', a=answer, q=prompt, s=prompt.replace('_____', answer), p=page, g='add.%d' % page))
    for module in WRITTEN:
        for group, question, answer, evidence in module.QA.get(hid, []):
            if answer not in getattr(module, 'IMAGE_CHECKED', ()):  # a few results exist only in the page image
                check(answer)
            check(evidence)
            out.append(dict(k='term', w=1, a=answer, q=question, s=evidence, p=page_of([evidence]), g=group))
    for module in WRITTEN:  # figure text, read on the page image; marked so the app can say so
        for group, question, answer, seen, page in getattr(module, 'IMAGE_QA', {}).get(hid, []):
            out.append(dict(k='term', w=1, img=1, a=answer, q=question, s=seen, p=page, g=group))
        for prompt, items, seen, page in getattr(module, 'IMAGE_LISTS', {}).get(hid, []):
            out.append(dict(k='enum', img=1, a=items, q=prompt, s=seen, p=page))
    for prompt, items in LISTS[hid] + [x for m in WRITTEN for x in m.LISTS.get(hid, [])]:
        for item in items:
            check(item)
        out.append(dict(k='enum', a=items, q=prompt, s=' '.join('• ' + item for item in items), p=page_of(items)))
    return out

def in_reading_order(pages, questions):
    """Sort a handout's questions the way the handout reads: page by page, and on each page in the
    PDF's text order (left column, then right). A question is placed where its sentence (or, for a
    list, its first item) is found, looked for on its own page first. One that cannot be found in the
    text, such as a figure read off the page image, stays right after the question listed before it on
    the same page, or else goes at the top of its page."""
    texts = [squash(' '.join(line for _, line in lines_of([page]))) for page in pages]
    starts = [sum(len(t) for t in texts[:i]) for i in range(len(texts))]
    whole = ''.join(texts)

    def found(q):
        if q['k'] == 'enum':
            keys = [squash(x)[:40] for x in q['a']]
        else:
            pieces = sorted(q['q'].split('_____'), key=len, reverse=True)
            keys = [squash(q.get('s', ''))[:40]] + [squash(p)[:40] for p in pieces] + [squash(q['a'])]
        keys = [k for k in keys if len(k) >= 6]
        page = min(max(q.get('p', 1), 1), len(texts)) - 1
        for k in keys:
            at = texts[page].find(k)
            if at != -1:
                return starts[page] + at
        for k in keys:
            at = whole.find(k)
            if at != -1:
                return at
        # read off a figure or table: placed at its caption ("Figure 2", or a quoted figure title)
        about = q['q'] + ' ' + q.get('s', '')
        ref = re.search(r'\b(figure|fig\.|table)\s*(\d+(?:\.\d+)?)', about, re.I)
        if ref:
            word = 'figure' if ref.group(1).lower().startswith('fig') else 'table'
            caption = re.compile(word + squash(ref.group(2)) + r'(?!\d)')
            for text, base in ((texts[page], starts[page]), (whole, 0)):
                hits = [m.start() for m in caption.finditer(text)]
                if hits:
                    return base + hits[-1]
        for title in re.findall(r'[“"]([^”"]{8,80})[”"]', about):
            at = texts[page].find(squash(title)[:40])
            if at != -1:
                return starts[page] + at
        return None

    keyed, last = [], None
    for i, q in enumerate(questions):
        at = found(q)
        page = min(max(q.get('p', 1), 1), len(texts)) - 1
        if at is None:
            at = last[0] if last and last[1] == page else starts[page]
        else:
            last = (at, page)
        keyed.append((at, i, q))
    return [q for _, _, q in sorted(keyed, key=lambda x: x[:2])]

# ------------------------------------------------------------------ titles, copy, write

def title_of(item, blocks):
    name = re.sub(r'\.pdf$', '', item['name'], flags=re.I)
    name = re.sub(r'\s*\(\d+\)$', '', name)
    if re.search(r'_Handout_', name) or name.startswith('(Finals'):
        first = next((b['x'] for b in blocks if b['t'] in 'hp' and 4 < len(b['x']) < 80), '')
        name = (first.title().replace('Aws ', 'AWS ') if first.isupper() else first) or name
    name = re.sub(r'^(Prelim_)?H\d+[_ ]|^\d{1,2}\s+|^0\d(?=IT)', '', name).replace('\\', '')
    return re.sub(r'\s+', ' ', name.replace('_', ' ')).strip()


def number_of(name):
    match = re.search(r'(?:^|_H|Handout_)(\d{1,2})', name)
    return int(match.group(1)) if match else 99


def course_code(item):
    match = re.search(r'\b([A-Z]{2}\d{4})\b', item['pages'][0])
    return match.group(1) if match else None


def drop_misfiled(items, skipped):
    """A handout carrying another course's code was put in the wrong subject folder."""
    codes = {}
    for item in items:
        codes.setdefault(classify(item['source'], item['rel'])[:4], []).append(course_code(item))
    own = {key: max(set(found), key=found.count) for key, found in codes.items()}
    kept = []
    for item in items:
        code, expected = course_code(item), own[classify(item['source'], item['rel'])[:4]]
        if code and expected and code != expected:
            skipped.append((item['rel'], 'misfiled: course %s in a %s folder' % (code, expected)))
        else:
            kept.append(item)
    return kept


def acronym_pattern(key):
    """Same matching as the app: the whole acronym, optionally plural or hyphenated (LAN-based), not inside a longer word."""
    return re.compile(r'(?<![\w-])' + re.escape(key) + r's?(?:-[A-Za-z0-9]+)*(?![\w-])')


def acronyms_of(hid, subject, blocks, questions):
    """The full forms of the acronyms this handout uses (tools/acronyms.py), for the app to show."""
    table = dict(next((g for name, g in GLOSSARY.items() if subject.startswith(name)), {}))
    table.update(ONLY.get(hid, {}))
    text = '\n'.join([b['x'] for b in blocks if b['t'] != 't'] + [c for b in blocks if b['t'] == 't' for r in b['r'] for c in r] +
                     [x for q in questions for x in [q['q'], q['s']] + ([q['a']] if isinstance(q['a'], str) else q['a'])])
    return {key: full for key, full in sorted(table.items()) if acronym_pattern(key).search(text)}


def reader_blocks(item):
    """What Read handout shows: the text with ruled tables rebuilt, the tables typed in from pictures,
    and what each figure shows, in words (tools/figures.py)."""
    view = blocks_of(item['pages'], item['tables'])
    for caption, rows, note in PICTURE_TABLES.get(item['id'], []):
        at = next((i for i, b in enumerate(view) if b['t'] != 't' and b['x'].startswith(caption)), None)
        if at is None:
            sys.exit('PICTURE_TABLES: caption not found in %s: %s' % (item['rel'], caption))
        view.insert(at, dict(t='t', l=0, r=rows, n=note, p=view[at]['p']))
    for row in FIGURES.get(item['id'], []):
        page, caption, text = row[:3]
        key = squash(row[3] if len(row) > 3 else caption)
        found = [i for i, b in enumerate(view) if b['t'] not in ('t', 'f') and key in squash(b['x'])]
        at = next((i for i in found if view[i]['p'] == page), found[0] if found else None)
        if at is None:
            sys.exit('figures.py: no block to place it after in %s: %s' % (item['rel'], row[3] if len(row) > 3 else caption))
        at += 1
        while at < len(view) and view[at]['t'] == 'f':  # after the figures already placed there
            at += 1
        view.insert(at, dict(t='f', c=caption, x=text, p=page))
    return view


def check_figures(hid, rel, questions, blocks):
    """Every figure question must be answerable from what Read handout shows: its answer (each item of a
    list) has to be in a figure description or in the handout's text."""
    figs = squash(' '.join(b['x'] for b in blocks if b['t'] == 'f'))
    text = squash(' '.join(b['x'] if b['t'] != 't' else ' '.join(c for r in b['r'] for c in r) for b in blocks))
    return ['%s: %r (%s)' % (rel.split('/')[-1], a, q['q'][:70]) for q in questions if q.get('img')
            for a in ([q['a']] if isinstance(q['a'], str) else q['a']) if squash(a) not in figs and squash(a) not in text]


def main(sources):
    missing = [s for s in sources if not os.path.isdir(s)]
    if missing:
        sys.exit('handout folder not found: %s\nPass the folder that holds your handouts: python3 tools/build.py "<folder>"' % ', '.join(missing))
    items, skipped = gather(sources)
    items = drop_misfiled(items, skipped)
    if not items:
        sys.exit('no handouts found in %s; nothing was changed' % ', '.join(sources))
    final = os.path.join(ROOT, 'handouts')
    target = final + '.new'  # swapped in only after every check has passed
    shutil.rmtree(target, ignore_errors=True)
    handouts, used, unreadable, raw = [], set(), [], 0
    for item in items:
        program, year, sem, subject, term = classify(item['source'], item['rel'])
        blocks = blocks_of(item['pages'])
        name = item['name'] if item['name'].lower().endswith('.pdf') else item['name'] + '.pdf'
        name = name.replace('\\', '').replace(':', '-').replace('?', '').replace('#', '')
        rel = '/'.join([program, year, sem, subject, term, name])
        if rel in used:
            rel = rel[:-4] + ' ' + item['id'] + '.pdf'
        used.add(rel)
        dest = os.path.join(target, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(item['path'], dest)
        questions = in_reading_order(item['pages'], reviewed(item['id'], item['pages'],
                                                             term_questions(blocks) + enum_questions(blocks)))
        handouts.append(dict(id=item['id'], program=program, year=year, sem=sem, subject=subject, term=term,
                             title=TITLES.get(item['id']) or title_of(item, blocks), n=number_of(item['name']), file='handouts/' + rel,
                             blocks=reader_blocks(item), questions=questions))
        handouts[-1]['acr'] = acronyms_of(item['id'], subject, handouts[-1]['blocks'], questions)
        unreadable += check_figures(item['id'], item['rel'], questions, handouts[-1]['blocks'])
        raw += len(questions)
        questions = curate(handouts[-1])['questions']  # repeats out, key questions marked (tools/curate.py)
        for q in questions:  # from the content, so saved progress never moves to another question
            q['id'] = '%s-%s' % (item['id'], hashlib.sha1(json.dumps([q['k'], q['a'], q['q']]).encode()).hexdigest()[:8])
    lost = set(PICTURE_TABLES) - {h['id'] for h in handouts}
    if lost:
        sys.exit('PICTURE_TABLES: no handout with id %s' % ', '.join(sorted(lost)))
    if unreadable:
        sys.exit('figures.py: these figure answers are not in any figure description:\n  ' + '\n  '.join(unreadable))
    lost = set(FIGURES) - {h['id'] for h in handouts}
    if lost:
        sys.exit('figures.py: no handout with id %s' % ', '.join(sorted(lost)))
    lost = set(ONLY) - {h['id'] for h in handouts}
    if lost:
        sys.exit('acronyms.py ONLY: no handout with id %s' % ', '.join(sorted(lost)))
    for name, table in GLOSSARY.items():
        used = {k for h in handouts if h['subject'].startswith(name) for k in h['acr']}
        if set(table) - used:
            sys.exit('acronyms.py: not used in any %s handout: %s' % (name, ', '.join(sorted(set(table) - used))))
    for name in sorted({h['subject'] for h in handouts}):  # repeats between a subject's handouts, prelim to final
        curate_subject([h for h in handouts if h['subject'] == name])
    order = TERMS + [NO_TERM]
    handouts.sort(key=lambda h: (h['program'], h['year'] == 'Other Subjects', -ord(h['year'][0]), h['sem'], subject_rank(h['subject']),
                                 h['subject'], order.index(h['term']), h['n'], h['title']))
    shutil.rmtree(final, ignore_errors=True)
    os.rename(target, final)
    os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
    with open(os.path.join(ROOT, 'data', 'data.js'), 'w', encoding='utf-8') as fh:
        fh.write('window.SV_DATA = ')
        json.dump(handouts, fh, ensure_ascii=False, separators=(',', ':'))
        fh.write(';\n')
    total = sum(len(h['questions']) for h in handouts)
    key = sum(1 for h in handouts for q in h['questions'] if q['l'] == 1)
    print('%d handouts, %d questions (%d key, %d detail; %d repeats or stand-alone-less prompts dropped from %d)' % (
        len(handouts), total, key, total - key, raw - total, raw))
    for rel, why in skipped:
        print('skipped:', rel, '-', why)
    for h in handouts:
        if len(h['questions']) < 3:
            print('few questions (%d): %s' % (len(h['questions']), h['file']))


if __name__ == '__main__':
    main(sys.argv[1:] or DEFAULT_SOURCES)
