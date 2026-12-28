# SPDX-License-Identifier: Apache-2.0
"""Check rebuilt PDFs against the release build. The replay checks both figures."""
import json
import sys
from pathlib import Path
from replay import digest, root

def check(folder):
    expected = json.loads((root / 'paper/pdf-digests.json').read_bytes())
    if set(expected) != {'manuscript.pdf', 'technical-note.pdf', 'summary-fr.pdf'}:
        raise ValueError('Incomplete PDF manifest')
    for name, sha in expected.items():
        path = folder / name
        if path.is_symlink() or digest(path) != sha:
            raise ValueError('PDF digest mismatch: ' + name)
    print('All three PDF hashes match.')

if __name__ == '__main__':
    check(Path(sys.argv[1]))
