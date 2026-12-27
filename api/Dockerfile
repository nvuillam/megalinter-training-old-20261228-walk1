FROM python:3.15
RUN apt-get update && apt-get install -y --no-install-recommends curl
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
USER 10001
ENTRYPOINT ["python", "-m", "patchwork.app"]
