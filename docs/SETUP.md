# Setup Guide

## Install dependencies

```bash
python -m venv venv
source venv/Scripts/activate  # Windows
pip install -r requirements.txt
```

## Run initial training

```bash
python train.py
```

## Start the API

```bash
python api/app.py
```

## Run tests

```bash
pytest
```
