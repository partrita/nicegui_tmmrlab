FROM python:3.11-slim

WORKDIR /app

COPY app/requirements.txt /app/requirements.txt
# requirements.txt is a complete lock export; --no-deps prevents pip from
# re-introducing excluded packages (e.g. orjson) via transitive metadata.
RUN pip install --no-cache-dir --no-deps -r /app/requirements.txt

COPY app/ /app/

ENV PORT=8080
EXPOSE 8080

CMD ["python", "main.py"]
