FROM python:3.9-slim

WORKDIR /.

RUN pip install flask && \
pip install redis && \
pip install flask_cors

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]