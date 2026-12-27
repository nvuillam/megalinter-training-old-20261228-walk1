FROM python:latest
RUN apt-get update && apt-get install -y curl
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
RUN useradd --create-home patchwork
USER patchwork
ENTRYPOINT ["python", "-m", "patchwork.app"]
