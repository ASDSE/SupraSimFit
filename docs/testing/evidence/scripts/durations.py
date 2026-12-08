"""Per-test outcome and duration from the serial run's JUnit XML and ``--durations`` log.

Usage: python docs/testing/evidence/scripts/durations.py RUN.xml RUN.log

Writes ``durations.csv`` into the evidence data folder (``evidence_data.DATA``).

``total_s`` is the JUnit time (setup + call + teardown, ``junit_duration_report=total``);
``setup_s``, ``call_s`` and ``teardown_s`` are the phases pytest's ``--durations=0
--durations-min=0`` table prints, to the 0.01 s it prints them.
"""

import collections
import csv
import re
import sys
import xml.etree.ElementTree as ET

from evidence_data import path as data_path

xml_path, log_path = sys.argv[1:3]
phases = collections.defaultdict(dict)
row = re.compile(r'^(\d+\.\d+)s (setup|call|teardown)\s+(\S.*)$')
for line in open(log_path, encoding='utf-8'):
    m = row.match(line.rstrip('\n'))
    if m:
        phases[m.group(3)][m.group(2)] = float(m.group(1))

out = csv.writer(open(data_path('durations.csv'), 'w', newline='', encoding='utf-8'), lineterminator='\n')
out.writerow(['nodeid', 'file', 'outcome', 'total_s', 'setup_s', 'call_s', 'teardown_s'])
for case in ET.parse(xml_path).getroot().iter('testcase'):
    path = case.get('file') or case.get('classname').replace('.', '/') + '.py'
    module = case.get('classname')
    # classname is the dotted module (plus class); rebuild the node id pytest prints.
    parts = module.split('.')
    for cut in range(len(parts), 0, -1):
        candidate = '/'.join(parts[:cut]) + '.py'
        try:
            open(candidate).close()
        except OSError:
            continue
        path, rest = candidate, parts[cut:]
        break
    nodeid = '::'.join([path, *rest, case.get('name')])
    outcome = 'passed'
    for child in case:
        if child.tag in ('failure', 'error'):
            outcome = child.tag
        elif child.tag == 'skipped':
            outcome = 'xfailed' if child.get('type') == 'pytest.xfail' else 'skipped'
    p = phases.get(nodeid, {})
    out.writerow(
        [nodeid, path, outcome, case.get('time'), p.get('setup', ''), p.get('call', ''), p.get('teardown', '')]
    )
