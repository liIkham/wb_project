#!/bin/sh
set -e

TRIES=0
MAX_TRIES=20

until python manage.py migrate --noinput
do
  TRIES=$((TRIES + 1))
  if [ "$TRIES" -ge "$MAX_TRIES" ]; then
    echo "Database is unavailable after ${MAX_TRIES} attempts."
    exit 1
  fi
  echo "Database is unavailable. Retrying in 3 seconds..."
  sleep 3
done

exec gunicorn config.wsgi:application --bind 0.0.0.0:8000
