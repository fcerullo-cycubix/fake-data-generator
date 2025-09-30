#!/usr/bin/env python3
"""
generate_fake_names.py

Generate synthetic test users (first_name, last_name, date_of_birth) using Faker.
Usage:
    python generate_fake_names.py --count 250 --min-age 18 --max-age 85 --seed 12345 --out fake_users.csv
"""

import argparse
import csv
from datetime import date
import random

from faker import Faker


def random_dob(fake: Faker, min_age: int, max_age: int) -> str:
    """Return a date of birth string in YYYY-MM-DD format for an age between min_age and max_age."""
    dob = fake.date_of_birth(minimum_age=min_age, maximum_age=max_age)
    return dob.strftime("%Y-%m-%d")


def generate_records(count: int, min_age: int, max_age: int, seed: int, locale: str = "en_US"):
    """Generate a list of dict records with first_name, last_name, date_of_birth."""
    fake = Faker(locale)
    Faker_seed_attr = getattr(Faker, "seed", None)
    # Seed both Faker and random for reproducibility
    fake.seed_instance(seed)
    random.seed(seed)

    rows = []
    for _ in range(count):
        first = fake.first_name()
        last = fake.last_name()
        dob = random_dob(fake, min_age, max_age)
        rows.append({"first_name": first, "last_name": last, "date_of_birth": dob})
    return rows


def write_csv(path: str, rows):
    """Write rows (list of dicts) to CSV with headers."""
    if not rows:
        return
    fieldnames = list(rows[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def parse_args():
    p = argparse.ArgumentParser(description="Generate fake user names and DOBs (YYYY-MM-DD) using Faker.")
    p.add_argument("--count", "-n", type=int, default=250, help="Number of records to generate.")
    p.add_argument("--min-age", type=int, default=18, help="Minimum age for date_of_birth.")
    p.add_argument("--max-age", type=int, default=85, help="Maximum age for date_of_birth.")
    p.add_argument("--seed", type=int, default=12345, help="Random seed for reproducibility.")
    p.add_argument("--out", "-o", type=str, default="fake_users.csv", help="Output CSV file path.")
    p.add_argument("--locale", type=str, default="en_US", help="Faker locale (e.g., en_US, en_GB).")
    return p.parse_args()


def main():
    args = parse_args()
    rows = generate_records(count=args.count, min_age=args.min_age, max_age=args.max_age, seed=args.seed, locale=args.locale)
    write_csv(args.out, rows)
    print(f"Generated {len(rows)} records -> {args.out}")


if __name__ == "__main__":
    main()