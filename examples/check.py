"""Exercise both skill packages without a network connection or a user profile."""
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parents[1]
job = root / 'skills/br-rn-job-hunt'
cv = root / 'skills/resume-ats-beater'
for folder in (job, cv):
    main = (folder / 'SKILL.md').read_text(encoding='utf8')
    assert main.startswith('---\nname: ' + folder.name + '\n')
    for doc in folder.rglob('*.md'):
        for href in re.findall(r'\]\(([^)]+)\)', doc.read_text(encoding='utf8')):
            if '://' not in href:
                assert (doc.parent / href).is_file(), href
modes = lambda f: set(re.findall(r'modo_[a-z]+', f.read_text(encoding='utf8'))) - {'modo_execucao'}
assert len(modes(cv / 'SKILL.md')) == 7
assert modes(cv / 'SKILL.md') == modes(cv / 'references/template-saida.md')

with TemporaryDirectory() as tmp:
    def run(script, *args):
        result = subprocess.run([sys.executable, '-B', job / 'scripts' / script, *args],
                                cwd=tmp, check=True, capture_output=True, text=True)
        return json.loads(result.stdout)

    stats = run('collect_ats.py', '--sources', job / 'examples/sources.json', '--output', 'snapshot.json')
    assert stats['sources']['not_consulted_manual'] == 1
    for expected in ('baseline', 'repeated'):
        result = run('review_jobs.py', '--input', job / 'examples/review.json')
        assert list(result.values()) == [expected]
    jobs = json.loads((Path(tmp) / 'work/history.json').read_text())
    assert len(jobs) == 1
    record = next(iter(jobs.values()))
    assert record['status'] == 'pending' and len(record['conflicting_reports']) == 2
print('Validated both packages, manual source coverage and conflict reconciliation.')
