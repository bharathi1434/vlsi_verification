import os
import yaml

CONFIG_FILE = "../config/test_config.yaml"

assert yaml.safe_load(open(CONFIG_FILE, "r")), \
       "ERROR: Invalid or empty YAML file."

with open(CONFIG_FILE, "r") as f:
    config = yaml.safe_load(f)

tests = config.get("tests", [])
os.system("make clean")

for test in tests:

    test_name = test["name"]
    seed = test["seed"]

    print(f"\nRunning {test_name} (seed={seed})...")

    os.system(f"make runc t={test_name} seed={seed}")

print("\nRegression completed.")

print("Generating summary...")

os.system("python3 ../scripts/log_analyzer.py")