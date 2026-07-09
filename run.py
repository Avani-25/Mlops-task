import pandas as pd
import numpy as np
import yaml
import json
import logging
import argparse
import time

parser = argparse.ArgumentParser()

parser.add_argument("--input", required=True)
parser.add_argument("--config", required=True)
parser.add_argument("--output", required=True)
parser.add_argument("--log-file", required=True)

args = parser.parse_args()

print("Arguments Loaded Successfully")
print("Input File:", args.input)
print("Config File:", args.config)
print("Output File:", args.output)
print("Log File:", args.log_file)

# Read config.yaml
with open(args.config, "r") as file:
    config = yaml.safe_load(file)

# Read values
seed = config["seed"]
window = config["window"]
version = config["version"]

# Set random seed
np.random.seed(seed)

print("\nConfig Loaded Successfully")
print("Seed:", seed)
print("Window:", window)
print("Version:", version)

# Configure logging
logging.basicConfig(
    filename=args.log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Program Started")
logging.info(f"Input File: {args.input}")
logging.info(f"Config Loaded: {config}")
logging.info("Metrics generated successfully")
print("Version:", version)