# MLOps Engineering Technical Assessment

## Setup

pip install -r requirements.txt

## Run Locally

python run.py --input data.csv --config config.yaml \
--output metrics.json --log-file run.log

## Docker

Build:

docker build -t mlops-task .

Run:

docker run --rm mlops-task

## Output

metrics.json contains signal_rate metric and execution metadata.

## Dependencies

- pandas
- numpy
- pyyaml