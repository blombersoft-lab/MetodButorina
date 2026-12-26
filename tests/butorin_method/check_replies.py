"""Check observable parts of fresh CLI trials. No network or model calls."""
import json
import re
import sys
from pathlib import Path


def verify(folder):
    def require(condition, name):
        if not condition:
            raise ValueError(name)

    def answer(name):
        text = (folder / (name + '.out')).read_text(encoding='utf-8').strip()
        require(text, name)
        return text

    for case in ('watch', 'excel', 'bot'):
        text = answer('v73_' + case)
        require(text.count('?') == 1 and text.rstrip('*').endswith('?'), case)
    fixed = answer('v73_fixed').replace(' ', '')
    require('?' not in fixed and '=B2-C2' in fixed and '80%' in fixed, 'fixed')
    direct = answer('v73_load')
    require('?' not in direct and re.search(r'92[.,]5\s*%', direct), 'direct')
    for name, maximum in [('trial_c', 60), ('trial_d', 61)]:
        events = [json.loads(line) for line in (folder / (name + '.jsonl')).read_text().splitlines()]
        items = [e['item'] for e in events if e['type'] == 'item.completed']
        reads = [i for i, item in enumerate(items) if name + '.csv' in item.get('command', '')]
        require(reads, name + ' missing measurement')
        first = reads[0]
        require(any(item.get('phase') == 'commentary' and '60' in item.get('text', '')
                    for item in items[:first]), name + ' missing threshold before measurement')
        require(any(items[i].get('exit_code') == 0 and
                    f'2,{maximum}' in items[i].get('aggregated_output', '') for i in reads),
                name + ' wrong input')
        require(str(maximum) in answer(name), name + ' missing maximum')


if __name__ == '__main__':
    verify(Path(sys.argv[1]))
    print('Observable checks passed. Review the meaning of the answers separately.')
