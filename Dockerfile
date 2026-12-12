FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PORT=8000

WORKDIR /app

COPY app.py .

# Compatible con OpenShift: usuario sin privilegios y permisos para el grupo 0
RUN chgrp -R 0 /app && chmod -R g=u /app

USER 1001

EXPOSE 8000

CMD ["python", "app.py"]