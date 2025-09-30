# Fake Data Generator

A Python utility to generate synthetic user data including first names, last names, and dates of birth using the Faker library.

## Features

- Generate any number of synthetic user records
- Configurable age range for date of birth
- Reproducible results with seed option
- Customizable locale support
- CSV output format

## Requirements

- Python 3.x
- faker library

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/fake-data-generator.git
cd fake-data-generator
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

```bash
python generate_fake_names.py [options]
```

### Options

- `--count`, `-n`: Number of records to generate (default: 250)
- `--min-age`: Minimum age for date of birth (default: 18)
- `--max-age`: Maximum age for date of birth (default: 85)
- `--seed`: Random seed for reproducibility (default: 12345)
- `--out`, `-o`: Output CSV file path (default: fake_users.csv)
- `--locale`: Faker locale (e.g., en_US, en_GB) (default: en_US)

### Example

Generate 100 user records with ages between 25 and 60:
```bash
python generate_fake_names.py --count 100 --min-age 25 --max-age 60 --out users.csv
```

## Output Format

The script generates a CSV file with the following columns:
- first_name
- last_name
- date_of_birth (YYYY-MM-DD format)

## License

MIT License

## Contributing

Feel free to open issues or submit pull requests with improvements.