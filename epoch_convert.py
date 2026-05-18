#!/usr/bin/env python3
"""EpochConvert – tiny CLI for epoch ↔ human‑readable date conversion.

Usage examples:
    epochconvert 1685606400                 # epoch → ISO‑8601 (UTC)
    epochconvert 1685606400 "%Y-%m-%d"    # epoch → custom format
    epochconvert "2023-06-01 12:00" --to-epoch  # date → epoch
"""
import argparse
import sys
import time
from datetime import datetime, timezone, timedelta

def parse_args():
    parser = argparse.ArgumentParser(description='Convert between Unix epoch timestamps and human‑readable dates.')
    parser.add_argument('value', help='epoch integer or date string')
    parser.add_argument('-f', '--format', default='%Y-%m-%dT%H:%M:%SZ',
                        help='strftime format for date output (default ISO‑8601 UTC)')
    parser.add_argument('--to-epoch', action='store_true',
                        help='force conversion from date string to epoch')
    return parser.parse_args()

def is_epoch(s: str) -> bool:
    return s.isdigit() or (s.startswith('-') and s[1:].isdigit())

def epoch_to_str(epoch: int, fmt: str) -> str:
    # Assume UTC unless format contains timezone info
    dt = datetime.fromtimestamp(epoch, tz=timezone.utc)
    return dt.strftime(fmt)

def str_to_epoch(date_str: str) -> int:
    # Try parsing ISO‑8601 first, then fall back to common formats
    try:
        # datetime.fromisoformat handles offset like '+02:00'
        dt = datetime.fromisoformat(date_str)
    except ValueError:
        # Fallback: try common formats without offset
        for fmt in ('%Y-%m-%d %H:%M:%S',
                    '%Y-%m-%d %H:%M',
                    '%Y-%m-%d'):
            try:
                dt = datetime.strptime(date_str, fmt)
                break
            except ValueError:
                continue
        else:
            raise ValueError('Unable to parse date string')
    # If no timezone info, assume local time
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc).astimezone(tz=None)
    return int(dt.timestamp())

def main():
    args = parse_args()
    val = args.value
    if args.to_epoch:
        # Force date → epoch
        try:
            epoch = str_to_epoch(val)
            print(epoch)
        except Exception as e:
            sys.stderr.write(f'Error: {e}\n')
            sys.exit(1)
    else:
        if is_epoch(val):
            # epoch → string
            epoch = int(val)
            print(epoch_to_str(epoch, args.format))
        else:
            # date string → epoch (auto‑detect)
            try:
                epoch = str_to_epoch(val)
                print(epoch)
            except Exception as e:
                sys.stderr.write(f'Error: {e}\n')
                sys.exit(1)

if __name__ == '__main__':
    main()
