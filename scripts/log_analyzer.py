import os
import yaml
import pandas as pd

CONFIG_FILE = "../config/test_config.yaml"
LOG_DIR = "../logs"
REPORT_DIR = "../reports"

os.makedirs(REPORT_DIR, exist_ok=True)

assert yaml.safe_load(open(CONFIG_FILE, "r")), \
       "ERROR: Invalid or empty YAML file."

with open(CONFIG_FILE, "r") as f:
    config = yaml.safe_load(f)

tests = config.get("tests", [])

summary = []

for test in tests:

    test_name = test["name"]

    log_file = os.path.join(LOG_DIR, f"{test_name}.log")

    info_count = 0
    warning_count = 0
    error_count = 0
    fatal_count = 0
    result = "FAILED"
    
    print(f"Looking for: {log_file}")
    print(f"Exists? {os.path.isfile(log_file)}")

    if os.path.isfile(log_file):

        with open(log_file, "r") as f:
            log_text = f.read()

        info_count = log_text.count("UVM_INFO")
        warning_count = log_text.count("UVM_WARNING")
        error_count = log_text.count("UVM_ERROR")
        fatal_count = log_text.count("UVM_FATAL")

        upper_log = log_text.upper()

        if ("TEST PASSED" in upper_log or
            "** UVM TEST PASSED **" in upper_log or
            "PASSED" in upper_log):

            result = "PASSED"

        if ("TEST FAILED" in upper_log or
            "** UVM TEST FAILED **" in upper_log or
            "FAILED" in upper_log):

            result = "FAILED"

        if error_count > 0 or fatal_count > 0:
            result = "FAILED"

    summary.append({
        "test": test_name,
        "errors": error_count,
        "warnings": warning_count,
        "fatals": fatal_count,
        "result": result
    })

df = pd.DataFrame(summary)

df.to_csv(os.path.join(REPORT_DIR, "summary.csv"), index=False)
df.to_excel(os.path.join(REPORT_DIR, "summary.xlsx"), index=False)

with open(os.path.join(REPORT_DIR, "summary.yaml"), "w") as f:
    yaml.dump(
        summary,
        f,
        default_flow_style=False,
        sort_keys=False
    )

print("Summary generated successfully.")