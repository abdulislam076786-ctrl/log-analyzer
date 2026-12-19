# Log Analyzer: Failed Login Detector

A small Python tool that reads Linux authentication logs (`auth.log`), counts failed login attempts per IP address, and flags IPs that cross a threshold as possible **brute force** attacks.

## Why I built this

SOC analysts spend a lot of time reviewing authentication logs. SIEM tools such as Splunk or Wazuh raise brute force alerts automatically. I built this script to understand how that detection works underneath: parse the logs, count events per source, and alert when a threshold is crossed.

## What it does

- Reads `auth.log` line by line
- Finds every `Failed password` entry
- Extracts the source IP address
- Counts failed attempts per IP
- Flags any IP with **3 or more** failed attempts as `SUSPICIOUS`

## How to run

Requirements: Python 3 (no extra libraries needed)

```bash
git clone https://github.com/<abdulislam076786-ctrl>/log-analyzer.git
cd log-analyzer
python analyzer.py
```

## Sample output

```
Failed login report
------------------------------
192.168.1.50: 4 failed attempts  <-- SUSPICIOUS
10.0.0.7: 1 failed attempts
```

`192.168.1.50` tried several passwords in a few seconds, including for `root` and `admin`, so it is flagged as a likely brute force source.

## Files

| File | Purpose |
|------|---------|
| `analyzer.py` | The detection script |
| `auth.log` | Sample authentication log used for testing |

## Configuration

Change the alert threshold by editing `LIMIT` at the top of `analyzer.py`:

```python
LIMIT = 3
```

## Skills shown

- Log analysis and parsing with Python
- Brute force detection logic (threshold-based alerting)
- Understanding of Linux authentication logs
- Git and GitHub workflow

## Future improvements

- Read real `/var/log/auth.log` files and accept the log path as an argument
- Detect a successful login from an IP that failed many times before (possible compromise)
- Add time windows (for example, 5 failures within 1 minute)
- Export results to CSV

## Disclaimer

The `auth.log` in this repo is sample data made for testing. It does not come from a real system.