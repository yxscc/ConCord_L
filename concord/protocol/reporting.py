"""Group warnings by their complete set of source lines, retaining all witnesses.

Execution contexts and query names explain a warning; they do not create extra
source-location reports. A different second location remains a separate report.
Missing locations retain their witness identity instead of collapsing to None.
"""
import hashlib
import json
import posixpath

REPORTING_UNIT = 'distinct-source-location-group'


def _json(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def source_location_key(finding):
    locations = set()
    incomplete = False
    for anchor in finding.get('anchors', {}).values():
        file, line = anchor.get('file'), anchor.get('line')
        if not isinstance(file, str) or not file or not isinstance(line, int) or isinstance(line, bool) or line < 1:
            incomplete = True
            continue
        locations.add((posixpath.normpath(file.replace('\\', '/')), line))
    known = tuple(sorted(locations))
    if known and not incomplete:
        return ('source-lines', known)
    # No fabricated location and no loss of unrelated unlocated witnesses.
    identity = finding.get('fingerprint') or hashlib.sha256(_json(finding).encode()).hexdigest()
    return ('incomplete-source-location', known, identity)


def deduplicate_findings(findings):
    groups = {}
    for finding in findings:
        for witness in finding.get('witnesses', [finding]):
            key = source_location_key(witness)
            packed = _json(key)
            if packed not in groups:
                group = dict(witness)
                group.update(reporting_unit=REPORTING_UNIT,
                             source_locations=[{'file': file, 'line': line} for file, line in key[1]],
                             patterns=[], witnesses=[],
                             fingerprint=hashlib.sha256(packed.encode()).hexdigest())
                groups[packed] = (group, set())
            group, seen = groups[packed]
            witness_key = _json(witness)
            if witness_key not in seen:
                group['witnesses'].append(witness)
                seen.add(witness_key)
            if witness['pattern'] not in group['patterns']:
                group['patterns'].append(witness['pattern'])
    result = []
    for packed, (group, _) in sorted(groups.items()):
        group['patterns'].sort()
        result.append(group)
    return result
