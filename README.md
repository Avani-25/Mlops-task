# MLOps Task

## Overview

This project is a simple MLOps pipeline that reads a CSV dataset and a YAML configuration file, processes the data, generates metrics, and logs the execution.

## Project Structure

```
mlops-task/
│── run.py
│── config.yaml
│── data.csv
│── requirements.txt
│── Dockerfile
│── README.md
│── metrics.json
│── run.log
```

## Requirements

- Python 3.11 or above
- Docker Desktop (optional for container execution)

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

## Output

The program generates:

- **metrics.json** – Contains summary metrics generated from the dataset.
- **run.log** – Contains execution logs of the program.

## Configuration

The configuration is stored in `config.yaml`.

Example:

```yaml
seed: 42
window: 5
version: "v1"
```

## Docker

Build the Docker image:

```bash
docker build -t mlops-task .
```

Run the Docker container:

```bash
docker run --rm mlops-task
```

## Technologies Used

- Python
- Pandas
- NumPy
- PyYAML
- JSON
- Logging
- Docker

## Author

**Avani Mohite**

AI & Data Science Engineer
