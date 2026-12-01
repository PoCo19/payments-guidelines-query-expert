"""Explicit source boundary for the NPCI submission; never edits source text."""
from urllib.parse import urlsplit


def official_url(value):
    try:
        u = urlsplit(value or '')
        return u.scheme == 'https' and u.hostname in ('www.npci.org.in', 'npci.org.in') and not u.username and not u.password and u.port in (None, 443)
    except ValueError:
        return False


def is_npci(document):
    issuer = str(document.get('issuer', '')).strip().upper()
    if issuer and issuer != 'NPCI':
        return False
    urls = [document.get(k) for k in ('source_listing', 'source_pdf', 'source_url')]
    urls += document.get('source_listings', [])
    return any(official_url(u) for u in urls if isinstance(u, str))


def validate_intake(config, item):
    if config.get('source_scope') == 'npci' and (item.get('issuer', '').strip().upper() != 'NPCI' or not official_url(item.get('source_url'))):
        raise ValueError('This library accepts NPCI documents with an official NPCI source URL only.')
    if config.get('source_scope')=='npci':
        from source_lifecycle import reject_withdrawn,DEFAULT_DB
        reject_withdrawn(item,config.get('monitor_db',DEFAULT_DB))


def validate_transition(current, target):
    if current.get('source_scope') == 'npci' and target.get('source_scope') != 'npci':
        raise ValueError('This NPCI-only app cannot activate or roll back to a mixed-source release. Historical releases are preserved separately.')
