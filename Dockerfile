FROM python:3-slim as stage1
WORKDIR /mypython
COPY requirements.txt .
RUN pip install -r requirements.txt

FROM stage1 as stage2
COPY . .
CMD ["python","app.py"]

