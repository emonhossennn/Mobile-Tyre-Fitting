"""File-managed, server-rendered job portfolio. No external image fetching."""
import json
import logging
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LOG = logging.getLogger(__name__)
IMAGE_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*\.(?:jpg|jpeg|png|webp)", re.I)
SERVICE_SLUGS = {
    "mobile-tyre-fitting",
    "mobile-tyre-repair",
    "mobile-tyre-replacement",
    "emergency-tyre-replacement",
    "locking-nut-removal",
    "onsite-tyre-fitting",
    "premium-tyre-service",
    "jump-start",
    "battery-replacement",
    "emergency-fuel-delivery",
    "emergency-tyre-repair",
"roadside-tyre-assistance",
"tyre-place-near-me",
}


def load_jobs(root=ROOT, strict=False):
    """Read approved entries in display order; skip bad entries safely in production."""
    root = Path(root)
    def invalid(message):
        if strict:
            raise ValueError(message)
        LOG.warning("Gallery: %s", message)
    try:
        data = json.loads((root / "gallery.json").read_text(encoding="utf-8"))
        rows = data["jobs"]
        if not isinstance(rows, list):
            raise ValueError("jobs must be a list")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        invalid(str(exc))
        return []
    jobs = []
    for i, row in enumerate(rows, 1):
        try:
            image, title, alt = (row[k].strip() for k in ("image", "title", "alt"))
            if not title or not alt:
                raise ValueError("title and alt text are required")
            if IMAGE_NAME.fullmatch(image):
                if not (root / "static" / "tee4tyre" / "jobs" / image).is_file():
                    raise ValueError(f"photo not found: {image}")
                src = "/static/tee4tyre/jobs/" + image
            else:
                url = urlsplit(image)
                if url.scheme != "https" or not url.hostname or url.username or url.password or any(c.isspace() for c in image):
                    raise ValueError("use a local image filename or a direct HTTPS image URL")
                src = image
            slug = row.get("service", "").strip()
            if slug and slug not in SERVICE_SLUGS:
                raise ValueError("unknown service slug")
            jobs.append(dict(image=src, title=title, alt=alt, location=row.get("location", "").strip(), service=slug, service_url=f"/services/{slug}/" if slug else ""))
        except (KeyError, TypeError, AttributeError, ValueError) as exc:
            invalid(f"entry {i}: {exc}")
    return jobs
