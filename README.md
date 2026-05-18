# EpochConvert

A **tiny** command‑line tool that converts Unix epoch timestamps to readable dates and back.

## Features
- Convert epoch → ISO‑8601 / local time
- Convert date string → epoch
- Supports optional timezone offset
- Zero‑dependency (pure Python 3)

## Installation
```bash
# Clone the repo (or just copy the single script)
git clone https://github.com/yourname/EpochConvert.git
cd EpochConvert
```
Make the script executable:
```bash
chmod +x epoch_convert.py
```
Optionally move it to a directory in your `$PATH`:
```bash
sudo mv epoch_convert.py /usr/local/bin/epochconvert
```

## Usage
```bash
# Convert epoch to human‑readable (default: UTC)
$ epochconvert 1685606400
2023-06-01T12:00:00Z

# Convert with a custom format
$ epochconvert 1685606400 "%Y-%m-%d %H:%M:%S"
2023-06-01 12:00:00

# Convert a date string to epoch (assumes local timezone unless offset given)
$ epochconvert "2023-06-01 12:00:00" --to-epoch
1685606400

# With timezone offset (+02:00)
$ epochconvert "2023-06-01 12:00:00+02:00" --to-epoch
1685602800
```

## Arguments
- **positional**: `value` – Either an epoch integer or a date string.
- `-f, --format "FORMAT"` – Output format for date strings (Python `strftime` syntax). Defaults to ISO‑8601.
- `--to-epoch` – Force conversion from date string to epoch.
- `-h, --help` – Show help.

## License
MIT – see LICENSE file.
