import csv
import time
import logging

logging.basicConfig(
    filename="rpa.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

MAX_RETRIES = 3
processed_ids = set()  # idempotency: remember what we already did


class BusinessException(Exception):
    """Bad data. Do not retry."""


def validate(row):
    if not row["amount"]:
        raise BusinessException("Amount is missing")
    try:
        float(row["amount"])
    except ValueError:
        raise BusinessException("Amount is not a number")


def process_item(row):
    # Simulates the real work (e.g., entering data into a system)
    # Could raise a system error like ConnectionError
    print(f"Processed invoice {row['id']} for {row['vendor']}")


def handle_row(row):
    if row["id"] in processed_ids:
        logging.info(f"Row {row['id']} already processed, skipping")
        return "skipped"

    validate(row)  # raises BusinessException if data is bad

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            process_item(row)
            processed_ids.add(row["id"])
            return "success"
        except Exception as e:  # system exception
            logging.warning(f"Row {row['id']} attempt {attempt} failed: {e}")
            if attempt == MAX_RETRIES:
                raise
            time.sleep(2)  # wait before retrying


results = {"success": 0, "business_failed": 0, "system_failed": 0}

with open("invoices.csv") as f:
    for row in csv.DictReader(f):
        try:
            status = handle_row(row)
            if status == "success":
                results["success"] += 1
                logging.info(f"Row {row['id']} succeeded")
        except BusinessException as e:
            results["business_failed"] += 1
            logging.error(f"Row {row['id']} BUSINESS error (no retry): {e}")
        except Exception as e:
            results["system_failed"] += 1
            logging.error(f"Row {row['id']} SYSTEM error after retries: {e}")
            # a real bot would send an email alert here

print(results)