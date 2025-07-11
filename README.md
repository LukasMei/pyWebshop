# Welcome to pyWeb 2025 project

## Install instructions for devs (on linux)

`python -m venv .venv`

`source .venv/bin/activete`

`python pip install -r requirements.txt`

`python manage.py runserver`

## Create a new app

`django-admin startapp <appname>`

## Branching and merge requests

I created dev for branch seperation for individual development

Not sure we'll use two different branches but
*IMPORTANT*
development must be done in seperate branches

### Workflow for linux

`git pull`

`git checkout -b feature_<name>`

`git push`

(can also be done in web-interface)
`git merge feature_<name> dev`

`git push`

---

## Deployment Checklist for pythonanywhere

### WebApp setup

- Set URL for static
  - `URL = /static/`
  - `Directory = /home/pywebshop25/webshop/static_production`
- Set URL for media
  - `URL = /media/`
  - `Directory = /home/pywebshop25/webshop/media`
- run `./startup.sh` this sets up the production environment and makes sure database migrations are in place
- as saftey check run `python manage.py check --deploy`

### make sure this is in the `/var/www/pywebshop25_eu_pythonanywhere_com_wsgi.py` file

``` python
# +++++++++++ DJANGO +++++++++++
# To use your own django app use code like this:
import os
import sys

# assuming your django settings file is at '/home/pyWebShop25/mysite/mysite/settings.py'
# and your manage.py is is at '/home/pyWebShop25/mysite/manage.py'
path = '/home/pyWebShop25/pywebshop25'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'webshop.settings'

# then:
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```
