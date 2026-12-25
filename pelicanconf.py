from themes.purepelican.settings import *

AUTHOR = 'Hendrik Schawe'
SITENAME = 'Hendrik Schawe'
SITEURL = 'https://academic.schawe.me'

from events import EVENTS
from publications import PUBLICATIONS, PREPRINTS
from documents import DOCUMENTS
import portfolio_sitemap

SINGLE_PAGE = True
DIRECT_TEMPLATES = ('index', '404')
FAVICON_SVG = '/img/logo.svg'

PLUGINS = [
    "theme_assets",
    "i18n_subsites",
    "doi_details",
    portfolio_sitemap,
]

DEFAULT_LANG = "en"
I18N_SUBSITES = {
    'de': {
        'SITE_DESCRIPTION': 'Hendrik Schawe',
    },
}

# files in content/extra, which belong to the root directory
ROOT_FILES = {
    'extra/manifest.json': 'manifest.json',
    'extra/favicon.ico': 'favicon.ico',
    'extra/googlee1eadb2ddedaa639.html': 'googlee1eadb2ddedaa639.html',
    'extra/BingSiteAuth.xml': 'BingSiteAuth.xml',
    'extra/cname': 'CNAME',
    'extra/robots.txt': 'robots.txt',
    'extra/_headers': '_headers',
    'extra/legacy_redirect.html': 'en/index.html',
}
STATIC_PATHS = [*ROOT_FILES, 'extra/icons', 'img', 'pdf']
EXTRA_PATH_METADATA = {source: {'path': target} for source, target in ROOT_FILES.items()}

SITE_DESCRIPTION = 'Hendrik Schawe'
FEATURED_IMAGE = 'https://academic.schawe.me/img/portrait.jpg'

# committed cache of the publication data, update with make refresh-doi
DOI_CACHE = 'doi_cache.json'

TIMEZONE = 'Europe/Berlin'

# Social widget
# (linktext, link, [font awesome symbol])
SOCIAL = (
    ('GitHub', 'https://github.com/surt91'),
    ('Email', 'mailto:hendrik.schawe+web@gmail.com', 'fas fa-envelope'),
    ('Twitter', 'https://twitter.com/surt91'),
    ('Google Scholar', 'https://scholar.google.de/citations?user=-BTuwLgAAAAJ', 'ai ai-google-scholar'),
    ('orcid', 'https://orcid.org/0000-0002-8197-1372', 'ai ai-orcid'),
    ('Blog', 'https://blog.schawe.me', 'fas fa-hand-spock'),
    ('4', None, 'ő'),
    ('63823568¹³¹⁰⁷²+1', None, "'"),
)

DEFAULT_PAGINATION = 3

# document-relative URLs when developing
RELATIVE_URLS = True
