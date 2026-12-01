from tests.settings import *

# The host, user and password come from the libpq environment variables.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'ool',
    }
}
