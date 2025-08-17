FROM Python:3.11

workdir /app

COPY requirements.txt .
RUN pip3 install -r requirements.txt
COPY services/data_loader/ .
CMD ["uvicorn", "app.py:app", "--host", "0.0.0.0", "--port", "8000"]