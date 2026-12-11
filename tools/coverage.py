#!/usr/bin/env python3
"""
Lists the handout sentences that no question actually asks about.  python3 tools/coverage.py [subject word]

A sentence counts as asked only when the text a question tests (its prompt with the answer filled in,
or for hand-written questions its evidence, or an enumeration's items) contains the sentence, or covers
at least half of it. Being somewhere in another question's source paragraph does not count.
Sentences deliberately skipped are listed in each questions_*.py SKIP with the reason.
"""
import json, os, re, sys
import pypdfium2 as pdfium
import build

os.chdir(build.ROOT)
data = json.loads(open('data/data.js', encoding='utf-8').read()[len('window.SV_DATA = '):-2])


def sentences_of(pages):
    page, text = 0, []
    for p, line in build.lines_of(pages):
        mark = build.BULLET.match(line)
        if mark or p != page:
            text.append('\n')
            page = p
        text.append(mark.group('text') if mark else line)
    joined = ' '.join(text)
    return [s.strip() for s in re.split(r'\n|(?<=[.?!:;])\s+(?=[A-Z“"(•])', joined) if len(s.strip()) >= 25]


def tested(q):
    if q['k'] == 'enum':
        return [build.squash(x) for x in q['a']]
    if q.get('w'):
        return [build.squash(q['s'])]
    return [build.squash(q['q'].replace('_____', q['a']))]


def covered(sentence, texts):
    low = build.squash(sentence)
    return any(low in t or (len(t) >= 0.5 * len(low) and t in low) for t in texts)


def skips():
    out = {}
    for module in build.WRITTEN:
        for hid, rows in getattr(module, 'SKIP', {}).items():
            out.setdefault(hid, []).extend(rows)
    return out


if __name__ == '__main__':
    word = (sys.argv[1] if len(sys.argv) > 1 else '').lower()
    skip = skips()
    for h in data:
        if word not in h['subject'].lower():
            continue
        doc = pdfium.PdfDocument(h['file'])
        pages = [doc[i].get_textpage().get_text_bounded() for i in range(len(doc))]
        texts = [t for q in h['questions'] for t in tested(q)]
        rules = [(build.squash(a), why) for a, why in skip.get(h['id'], [])]
        missing, skipped = [], []
        all_sentences = sentences_of(pages)
        for s in all_sentences:
            if covered(s, texts):
                continue
            why = next((w for a, w in rules if a and a in build.squash(s)), None)
            (skipped if why else missing).append((s, why))
        print('\n##### %s %s | %d of %d sentences: %d without a question, %d skipped'
              % (h['id'], h['title'], len(missing) + len(skipped), len(all_sentences), len(missing), len(skipped)))
        for s, _ in missing:
            print('- ', s)
        for s, why in skipped:
            print('  skip (%s): %s' % (why, s[:110]))
