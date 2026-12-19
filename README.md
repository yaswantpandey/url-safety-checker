# URL Safety Checker

Inspect HTTP and HTTPS hostnames, user information, ports and encoded addresses without visiting a website.

## Quick start

Use Python 3.12 or later. This project uses only the Python standard library. These examples use the Windows Python launcher. On Linux and macOS, replace `py` with `python3`.

```powershell
git clone https://github.com/yaswantpandey/url-safety-checker.git
cd url-safety-checker
py main.py
py main.py "https://example.org/docs"
```

The default example contains user information before an IP address. Read the parsed `host` and `indicators` fields to see the destination and why the example deserves scrutiny. The second command analyzes a plain HTTPS URL.

## Working with the results

This is a structural check. A URL with no flags can still lead to harmful content. Avoid pasting private links or access tokens into the terminal.

## Tests

Run the tests from the repository root.

```powershell
py -B -m unittest discover -v
```
