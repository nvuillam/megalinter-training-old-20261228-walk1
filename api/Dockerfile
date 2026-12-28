FROM python:3.15
COPY . /app
WORKDIR /app
RUN pip install --no-cache-dir -r requirements.txt
USER 10001
ENTRYPOINT ["python", "-m", "patchwork.app"]
