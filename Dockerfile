FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
RUN useradd -m -u 1000 user
WORKDIR /app
COPY --chown=user:user . /app
USER user
EXPOSE 7860
CMD ["python", "main.py", "--host", "0.0.0.0", "--port", "7860", "--no-browser"]
