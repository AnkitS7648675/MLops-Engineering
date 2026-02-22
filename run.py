import argparse
import pandas as pd
import numpy as np
import yaml
import json
import logging
import time
import os
import sys


def setup_logger(log_file):
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )


def write_error(output_path, version, message):
    error_json = {
        "version": version,
        "status": "error",
        "error_message": message,
    }

    with open(output_path, "w") as f:
        json.dump(error_json, f, indent=4)

    logging.error(message)
    sys.exit(1)


def main(args):
    start_time = time.time()

    try:
        logging.info("Job started")

        # -------------------------
        # Load Config
        # -------------------------
        if not os.path.exists(args.config):
            write_error(args.output, "unknown", "Config file missing")

        with open(args.config, "r") as f:
            config = yaml.safe_load(f)

        seed = config["seed"]
        window = config["window"]
        version = config["version"]

        np.random.seed(seed)

        logging.info(
            f"Config loaded: seed={seed}, window={window}, version={version}"
        )

        # -------------------------
        # Load Data
        # -------------------------
        if not os.path.exists(args.input):
            write_error(args.output, version, "Input file missing")

        df = pd.read_csv(args.input)

        if df.empty:
            write_error(args.output, version, "Input file is empty")

        if "close" not in df.columns:
            write_error(args.output, version, "Missing 'close' column")

        logging.info(f"Data loaded: {len(df)} rows")

        # -------------------------
        # Rolling Mean
        # -------------------------
        df["rolling_mean"] = df["close"].rolling(window=window).mean()
        logging.info(f"Rolling mean calculated with window={window}")

        # -------------------------
        # Signal Generation
        # -------------------------
        df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)
        logging.info("Signals generated")

        # -------------------------
        # Metrics
        # -------------------------
        rows_processed = len(df)
        signal_rate = df["signal"].mean()

        latency_ms = int((time.time() - start_time) * 1000)

        metrics = {
            "version": version,
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": round(float(signal_rate), 4),
            "latency_ms": latency_ms,
            "seed": seed,
            "status": "success",
        }

        with open(args.output, "w") as f:
            json.dump(metrics, f, indent=4)

        logging.info(
            f"Metrics: signal_rate={signal_rate}, rows_processed={rows_processed}"
        )
        logging.info(f"Job completed successfully in {latency_ms}ms")

        print(json.dumps(metrics, indent=4))

    except Exception as e:
        write_error(args.output, "v1", str(e))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)

    args = parser.parse_args()

    setup_logger(args.log_file)
    main(args)