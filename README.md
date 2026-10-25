# concert-maxxing

Watches my Spotify top artists, finds upcoming shows near me on Ticketmaster, and DMs me on Discord before tickets go on sale.

**Stack:** Python · Flask · PostgreSQL · Spotify API · Ticketmaster API · discord.py · APScheduler · Railway

## Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in your keys

createdb concert_maxxing
flask --app run db init      # first time only
flask --app run db migrate -m "message"
flask --app run db upgrade

flask --app run run --debug
pytest
```

## Project layout

```
app/
  __init__.py      Flask app factory
  extensions.py    db + migrate instances
  routes.py        /health, /login, /callback (Spotify OAuth)
  spotify.py       Phase 1
  ticketmaster.py  Phase 2
  models.py        Phase 3
  sync.py          Phase 4
  bot.py           Phase 5
  scheduler.py     Phase 6
tests/
config.py          env-driven config
run.py             entrypoint
Procfile           Railway / gunicorn
```
