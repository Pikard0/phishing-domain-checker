# Domain Availability Checker

Python utility for checking a list of domains against an active phishing blacklist and saving the results.

## Run

```bash
python script.py
```

The script writes its report to `results.txt`. Review the source before using it against a large list of domains and respect the terms and rate limits of the upstream service.

## Stack

Python, HTTP requests and plain-text reporting.

> This tool is for defensive research and learning. A result is only an indicator and should not be treated as a complete security verdict.
