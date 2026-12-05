"""Local, file-managed company logos. No network requests."""
import json
import logging
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
LOG = logging.getLogger(__name__)
FILENAME = re.compile(r'[A-Za-z0-9][A-Za-z0-9_-]*\.(?:webp|png|jpg|jpeg|svg)', re.I)


def load_companies(root=ROOT, strict=False):
    root = Path(root)
    def invalid(message):
        if strict:
            raise ValueError(message)
        LOG.warning('Company logos: %s', message)
    try:
        rows = json.loads((root / 'companies.json').read_text(encoding='utf-8'))['companies']
        if not isinstance(rows, list):
            raise ValueError('companies must be a list')
    except (OSError, ValueError, KeyError, TypeError) as exc:
        invalid(str(exc))
        return []
    companies = []
    seen = set()
    for i, row in enumerate(rows, 1):
        try:
            name = row['name'].strip()
            image = row['image'].strip()
            if not name or not FILENAME.fullmatch(image):
                raise ValueError('provide a name and local image filename')
            if name.casefold() in seen:
                raise ValueError('duplicate company name')
            if not (root / 'static' / 'tee4tyre' / 'companies' / image).is_file():
                raise ValueError(f'logo not found: {image}')
            seen.add(name.casefold())
            companies.append({'name': name, 'image': '/static/tee4tyre/companies/' + image})
        except (KeyError, ValueError, TypeError, AttributeError) as exc:
            invalid(f'entry {i}: {exc}')
    return companies
