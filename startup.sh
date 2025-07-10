#! /bin/bash

# TODO: enable security features

#initialize starting data
python manage.py seed_data.py || exit

# setup db scripts
python manage.py makemigrations || exit

# run db scrupts
python manage.py migrate || exit

# start project - dev mode
# python manage.py runserver 0.0.0.0:8000 || exit

# start project - prod mode
# gunicorn --bind 0.0.0.0:8000 --workers 1 my_docker_django_app.wsgi:application