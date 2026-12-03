"""Validation helpers for publishing ready-to-serve GitHub applications."""

import hashlib
import re
from urllib.parse import urlsplit


class AppDeploymentError(ValueError):
    pass


_OWNER_RE = re.compile(r'^[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$')
_REPO_RE = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$')
_BRANCH_RE = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._/-]{0,127}$')
_APP_SLUG_RE = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_-]{0,47}$')
_TOKEN_RE = re.compile(r'^[a-f0-9]{32}$')


def normalize_public_github_url(value):
    """Return a canonical HTTPS clone URL for one public GitHub repository."""
    if not isinstance(value, str) or not value or len(value) > 500:
        raise AppDeploymentError('Enter a GitHub repository URL.')

    try:
        parsed = urlsplit(value.strip())
    except ValueError:
        raise AppDeploymentError('The repository URL is invalid.')

    try:
        has_port = parsed.port is not None
    except ValueError:
        raise AppDeploymentError('The repository URL is invalid.')

    if (parsed.scheme != 'https' or parsed.hostname != 'github.com'
            or parsed.username or parsed.password or has_port
            or parsed.query or parsed.fragment or '%' in parsed.path):
        raise AppDeploymentError('Use an HTTPS URL from github.com without credentials or query parameters.')

    parts = parsed.path.strip('/').split('/')
    if len(parts) != 2:
        raise AppDeploymentError('Use the repository page URL, for example https://github.com/owner/project.')

    owner, repository = parts
    if repository.endswith('.git'):
        repository = repository[:-4]
    if (not _OWNER_RE.fullmatch(owner) or not _REPO_RE.fullmatch(repository)
            or '..' in repository or repository.endswith('.') or repository.endswith('-')):
        raise AppDeploymentError('The GitHub owner or repository name is invalid.')

    return 'https://github.com/%s/%s.git' % (owner, repository)


def validate_git_branch(value):
    if not isinstance(value, str) or not _BRANCH_RE.fullmatch(value):
        raise AppDeploymentError('The branch name contains unsupported characters.')
    components = value.split('/')
    if ('..' in value or '//' in value or value.endswith(('/', '.'))
            or any(not part or part.startswith('.') or part.endswith('.lock') for part in components)):
        raise AppDeploymentError('The branch name is not a valid Git branch.')
    return value


def validate_app_slug(value):
    if not isinstance(value, str) or not _APP_SLUG_RE.fullmatch(value):
        raise AppDeploymentError('Use an app name with letters, numbers, hyphens, or underscores.')
    return value


def deployment_status_path(domain, token):
    """Build a private status path from a validated domain and random token."""
    if not isinstance(token, str) or not _TOKEN_RE.fullmatch(token):
        raise AppDeploymentError('The deployment status token is invalid.')
    domain_key = hashlib.sha256(domain.encode('utf-8')).hexdigest()[:16]
    return '/home/cyberpanel/community-app-deploy-%s-%s.json' % (domain_key, token)
