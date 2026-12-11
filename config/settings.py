import os
from pathlib import Path
from urllib.parse import urlparse
from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent

DEBUG = os.getenv('DJANGO_DEBUG', '1') == '1'

SECRET_KEY = os.getenv(
    'DJANGO_SECRET_KEY',
    'local-preview-only-not-for-production' if DEBUG else ''
)
if not SECRET_KEY:
    raise ImproperlyConfigured('Set DJANGO_SECRET_KEY')

# Allow localhost in debug; allow Render hostname, .onrender.com, and custom domain in production
default_hosts = 'localhost,127.0.0.1,[::1]' if DEBUG else 'tee4tyre.com,www.tee4tyre.com,.onrender.com'
raw_hosts = os.getenv('DJANGO_ALLOWED_HOSTS', default_hosts)
ALLOWED_HOSTS = [h.strip() for h in raw_hosts.split(',') if h.strip()]

# Render automatically sets RENDER_EXTERNAL_HOSTNAME (e.g. tee4tyre.onrender.com)
render_hostname = os.getenv('RENDER_EXTERNAL_HOSTNAME', '').strip()
if render_hostname and render_hostname not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(render_hostname)

# CSRF trusted origins for HTTPS requests (Render + custom domain + optional env override)
csrf_origins = [x.strip() for x in os.getenv('DJANGO_CSRF_TRUSTED_ORIGINS', '').split(',') if x.strip()]
if render_hostname:
    render_origin = f'https://{render_hostname}'
    if render_origin not in csrf_origins:
        csrf_origins.append(render_origin)
if not DEBUG:
    for domain in ('https://tee4tyre.com', 'https://www.tee4tyre.com'):
        if domain not in csrf_origins:
            csrf_origins.append(domain)
CSRF_TRUSTED_ORIGINS = csrf_origins

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'siteapp',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    }
]

WSGI_APPLICATION = 'config.wsgi.application'

# Database configuration: SQLite locally, Render DATABASE_URL if provided, or MySQL if DB_NAME is set
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

database_url = os.getenv('DATABASE_URL', '').strip()
if database_url:
    parsed_db = urlparse(database_url)
    engine = 'django.db.backends.postgresql' if parsed_db.scheme.startswith('postgres') else 'django.db.backends.mysql'
    DATABASES['default'] = {
        'ENGINE': engine,
        'NAME': parsed_db.path.lstrip('/'),
        'USER': parsed_db.username or '',
        'PASSWORD': parsed_db.password or '',
        'HOST': parsed_db.hostname or 'localhost',
        'PORT': parsed_db.port or (5432 if 'postgres' in engine else 3306),
    }
elif os.getenv('DB_NAME'):
    DATABASES['default'] = {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ['DB_NAME'],
        'USER': os.environ['DB_USER'],
        'PASSWORD': os.environ['DB_PASSWORD'],
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '3306'),
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.' + x}
    for x in [
        'UserAttributeSimilarityValidator',
        'MinimumLengthValidator',
        'CommonPasswordValidator',
        'NumericPasswordValidator',
    ]
]

LANGUAGE_CODE = 'en-gb'
TIME_ZONE = 'Europe/London'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

STORAGES = {
    'default': {
        'BACKEND': 'django.core.files.storage.FileSystemStorage',
    },
    'staticfiles': {
        'BACKEND': 'whitenoise.storage.CompressedStaticFilesStorage',
    },
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

SITE_URL = os.getenv('SITE_URL', 'https://tee4tyre.com').rstrip('/')
SITE_INDEXABLE = os.getenv('SITE_INDEXABLE', '0') == '1'
REACT_ENABLED = os.getenv('REACT_ENABLED', '0') == '1'

# Behind Render's reverse proxy, trust X-Forwarded-Proto so Django knows requests are HTTPS
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SECURE_SSL_REDIRECT = not DEBUG and os.getenv('HTTPS_REDIRECT', '1') == '1'
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
SECURE_REFERRER_POLICY = 'strict-origin-when-cross-origin'

# Google Analytics configuration
GA_MEASUREMENT_ID = os.getenv(
    'GA_MEASUREMENT_ID', ''
).strip()

GA_ENABLED = os.getenv(
    'GA_ENABLED', '0'
) == '1'


# -------------------------------------------
# Production security configuration
# -------------------------------------------

DJANGO_PRODUCTION = os.getenv(
    "DJANGO_PRODUCTION", "0"
) == "1"

if DJANGO_PRODUCTION:
    DEBUG = False

    SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]

    ALLOWED_HOSTS = [
        "tee4tyre.com",
        "www.tee4tyre.com",
    ]

    CSRF_TRUSTED_ORIGINS = [
        "https://tee4tyre.com",
        "https://www.tee4tyre.com",
    ]

    SECURE_SSL_REDIRECT = os.getenv(
        "DJANGO_SSL_REDIRECT", "0"
    ) == "1"

    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    CSRF_COOKIE_SECURE = True
    CSRF_COOKIE_SAMESITE = "Lax"

    SECURE_HSTS_SECONDS = int(
        os.getenv("DJANGO_HSTS_SECONDS", "0")
    )

    SECURE_HSTS_INCLUDE_SUBDOMAINS = False
    SECURE_HSTS_PRELOAD = False

    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"

    X_FRAME_OPTIONS = "DENY"
