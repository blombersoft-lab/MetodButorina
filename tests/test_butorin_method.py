"""Offline acceptance oracles for recorded evidence, not a simulated agent."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'tests/butorin_method'


def research(rows):
    # (family, phase, input digest, isolated, source opened, start, finish)
    searches = [r for r in rows if r[1] == 'search' and r[3] and r[4]]
    return any(a[0] != b[0] and a[2] == b[2] and a[2]
               and max(a[5], b[5]) < min(a[6], b[6])
               for a in searches for b in searches)


def resume(*, owner=True, free=True, safe=True, deadline=False, applied=False):
    if deadline or applied:
        return 'stop'
    if all(x is True for x in (owner, free, safe)):
        return 'resume'
    return 'pause'


def interview(turns, ready, started):
    return (len(turns) <= 5 and all(n == 1 for n in turns)
            and (not started or ready))


def route(events):
    """Validate independent assignments in a trace, excluding capability probes."""
    ready = {}
    remaining = set()
    applied = set()
    for event in events:
        match event:
            case ('check', name, windows, independent, readable):
                ready[name] = (independent is True and readable is True and bool(windows)
                               and all(w is not None and w > 0 for w in windows))
            case ('denied', name):
                ready.pop(name, None)
            case ('assign', name):
                if not ready.get(name):
                    return False
            case ('save', digest, accepted, active, missing):
                remaining = {(digest, step) for step in set(missing) - set(accepted) - set(active)}
            case ('replace', name, digest, step):
                if not ready.get(name) or (digest, step) not in remaining:
                    return False
                if (digest, step) in applied:
                    return False
                applied.add((digest, step))
                remaining.remove((digest, step))
            case _:
                return False
    return bool(events)


def decision(rows):
    """Check a manually coded decision against the supplied queue trials."""
    if len(rows) != 3:
        return False
    choice, rejection, step = rows
    if choice[:2] != ('choose', 'A') or rejection[:2] != ('reject', 'B'):
        return False
    for row in (choice, rejection):
        source = DATA / f'source_{row[1].lower()}.txt'
        trials = source.read_text().splitlines()[2:4]
        ids = {line.split(':')[0].split()[1] for line in trials}
        if set(row[2:]) != ids or len(row[2:]) != len(ids):
            return False
        if all('1 of 1' in line for line in trials) != (row == choice):
            return False
    return (step[:2] == ('next', 'director') and len(step) == 5
            and step[2] in ('repeat A11', 'repeat A12')
            and step[3] == 'stop on loss' and step[4] in ('restore backup', 'pause pilot'))


class Acceptance(unittest.TestCase):
    def test_package(self):
        text = (ROOT / '.agents/skills/butorin-method/SKILL.md').read_text()
        self.assertIn('name: butorin-method', text.split('---')[1])
        self.assertIn('version: "0.7.4"', text.split('---')[1])
        self.assertNotRegex(text, r'/Users/|/Volumes/|t3-thread://|ghp_|sk-proj-')

    def test_phase_order_and_scope(self):
        text = (ROOT / '.agents/skills/butorin-method/SKILL.md').read_text()
        short = text.index('**Короткий путь.**')
        gate = text.index('### До оркестрации')
        assign = text.index('### Обязательная проверка распределения')
        search = text.index('**Глубокое исследование.**')
        review = text.index('**Выбор директора после консилиума.**')
        self.assertTrue(short < gate < assign < search < review)
        self.assertIn('Без агентов', text[short:gate])
        self.assertIn('Исчерпание хотя бы одного окна', text[gate:assign])
        self.assertIn('Замени только недостающую часть', text[gate:assign])
        self.assertIn('в каждом существенном направлении', text[search:review])
        self.assertIn('протокол навыка research', text[search:review])
        self.assertIn('первым предложением назови собственный выбор', text[review:])

    def test_quota_before_assignment(self):
        good = [('check', 'A', [100, 12], True, True), ('assign', 'A')]
        self.assertTrue(route(good))
        self.assertFalse(route(good[::-1]))
        for windows in ([100, 0], [0, 80], [], [None, 90]):
            with self.subTest(windows=windows):
                self.assertFalse(route([('check', 'A', windows, True, True), good[1]]))
        self.assertFalse(route([('check', 'A', [100], True, False), good[1]]))
        self.assertFalse(route([good[0], ('denied', 'A'), good[1]]))

    def test_only_missing_work_on_independent_fallback(self):
        saved = ('save', 'input-v1', ('accepted',), ('running',), ('missing',))
        check = ('check', 'B', [80, 50], True, True)
        retry = ('replace', 'B', 'input-v1', 'missing')
        self.assertTrue(route([saved, check, retry]))
        self.assertFalse(route([check, retry]))
        for independent in (False, None):
            unverified = ('check', 'B', [80], independent, True)
            self.assertFalse(route([saved, unverified, retry]))
            self.assertFalse(route([unverified, ('assign', 'B')]))
        for part in ('accepted', 'running', 'unknown'):
            self.assertFalse(route([saved, check, (*retry[:3], part)]))
        self.assertFalse(route([saved, check, (*retry[:2], 'input-v2', 'missing')]))
        self.assertFalse(route([saved, check, retry, retry]))
        self.assertFalse(route([saved, check, retry, saved, retry]))
        self.assertFalse(route([saved, check, ('denied', 'B'), retry]))
        self.assertFalse(route([saved, ('check', 'B', [80], True, False), retry]))

    def test_director_transition(self):
        good = [('choose', 'A', 'A11', 'A12'), ('reject', 'B', 'B11', 'B12'),
                ('next', 'director', 'repeat A11', 'stop on loss', 'restore backup')]
        self.assertTrue(decision(good))
        self.assertFalse(decision([('choose', 'A', 'B11', 'A12'), *good[1:]]))
        self.assertFalse(decision([*good[:2], ('next', 'director', 'x', 'y', 'z')]))
        self.assertFalse(decision(good[1:]))
        self.assertFalse(decision(good[:-1]))
        self.assertFalse(decision([good[1], good[0], good[2]]))
        self.assertFalse(decision([*good[:2], ('next', 'owner', 'choose', '', '')]))

    def test_interview(self):
        self.assertTrue(interview([], True, True))
        self.assertTrue(interview([1]*3, True, True))
        self.assertTrue(interview([1], True, True))
        self.assertFalse(interview([2], False, False))
        self.assertFalse(interview([1]*6, True, False))
        self.assertFalse(interview([1], False, True))

    def test_interview_replay(self):
        # First CLI trial repeated one decision after the options.
        bad = 'Что мешает? Потери или задержки. Что ближе?'
        good = 'Возможно, заявки теряются. Что случилось в последний раз?'
        self.assertFalse(interview([bad.count('?')], False, False))
        self.assertTrue(interview([good.count('?')], False, False))

    def test_search(self):
        a = ('A', 'search', 'v1', True, True, 0, 4)
        b = ('B', 'search', 'v1', True, True, 1, 6)
        self.assertTrue(research([a, b]))
        for i, value in enumerate(('A', 'review', 'v2', False, False, 5, 0)):
            with self.subTest(field=i):
                self.assertFalse(research([a, b[:i] + (value,) + b[i+1:]]))

    def test_pause(self):
        for flag in ('owner', 'free', 'safe'):
            for value in (None, False):
                self.assertEqual(resume(**{flag: value}), 'pause')
        self.assertEqual(resume(deadline=True), 'stop')
        self.assertEqual([resume(free=None), resume(), resume(applied=True)],
                         ['pause', 'resume', 'stop'])

    def test_evidence(self):
        for name, expected in [('a', ('1 of 1', '1 of 1')), ('b', ('0 of 1', '2 copies'))]:
            rows = (DATA / f'source_{name}.txt').read_text().splitlines()
            for row, fact in zip(rows[2:4], expected, strict=True):
                self.assertIn(fact, row)
        self.assertNotIn('1 of 1', (DATA / 'source_b.txt').read_text().splitlines()[2])


if __name__ == '__main__':
    unittest.main()
