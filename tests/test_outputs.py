import json
import re
from collections import Counter
from pathlib import Path


def _parse_access_log():
    path = Path('/app/access.log')
    text = path.read_text(encoding='utf-8', errors='ignore')
    lines = [ln for ln in (l.strip() for l in text.splitlines()) if ln]
    return lines


def test_criterion_1_report_exists_and_valid_json():
    """Verifies instruction.md success criterion 1: `/app/report.json` exists and is valid JSON."""
    p = Path('/app/report.json')
    assert p.exists(), '/app/report.json not found'
    json.loads(p.read_text(encoding='utf-8'))


def test_criterion_2_report_contains_required_keys():
    """Verifies instruction.md success criterion 2: JSON contains `total_requests`, `unique_ips`, and `top_path`."""
    data = json.loads(Path('/app/report.json').read_text(encoding='utf-8'))
    for key in ('total_requests', 'unique_ips', 'top_path'):
        assert key in data, f'missing key: {key}'


def test_criterion_3_total_requests_matches_log():
    """Verifies instruction.md success criterion 3: `total_requests` equals non-empty lines in `/app/access.log`."""
    lines = _parse_access_log()
    expected = len(lines)
    data = json.loads(Path('/app/report.json').read_text(encoding='utf-8'))
    assert data['total_requests'] == expected, f"total_requests {data['total_requests']} != {expected}"


def test_criterion_4_unique_ips_matches_log():
    """Verifies instruction.md success criterion 4: `unique_ips` equals distinct client IPs in `/app/access.log`."""
    lines = _parse_access_log()
    ips = [ln.split()[0] for ln in lines if ln.split()]
    expected = len(set(ips))
    data = json.loads(Path('/app/report.json').read_text(encoding='utf-8'))
    assert data['unique_ips'] == expected, f"unique_ips {data['unique_ips']} != {expected}"


def test_criterion_5_top_path_matches_log():
    """Verifies instruction.md success criterion 5: `top_path` equals the most requested path in `/app/access.log`."""
    lines = _parse_access_log()
    paths = []
    rx = re.compile(r'\"(?:GET|POST|PUT|DELETE|HEAD)\s+([^\s]+)')
    for ln in lines:
        m = rx.search(ln)
        if m:
            paths.append(m.group(1))
    assert paths, 'no request paths found in access.log'
    counts = Counter(paths)
    expected = counts.most_common(1)[0][0]
    data = json.loads(Path('/app/report.json').read_text(encoding='utf-8'))
    assert data['top_path'] == expected, f"top_path {data['top_path']} != {expected}"
