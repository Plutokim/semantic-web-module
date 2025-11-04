FROM python:3.11-slim

RUN pip install --no-cache-dir SPARQLWrapper
RUN pip install --no-cache-dir rdflib

WORKDIR /app
COPY . .