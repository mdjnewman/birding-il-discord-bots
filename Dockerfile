FROM python:3.14.6-alpine3.24
LABEL org.opencontainers.image.source=https://github.com/mdjnewman/birding-il-discord-bots

WORKDIR /app

COPY birding_il_bots/requirements.txt birding_il_bots/requirements.txt

RUN pip install --no-cache-dir -r birding_il_bots/requirements.txt

COPY birding_il_bots/ birding_il_bots/

CMD [ "python", "-m", "birding_il_bots.main" ]
