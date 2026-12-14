# python-playwright-bdd
Playground to test automation learning with Python, Playwright and BDD


## Note

This is a quick test on Playwright (Python). Dataset is not secure and would need an injection either from a secret or password store at run time.

## Todo

* Add tagging for selecting scenario and bidirectional link (scenario-requirement)
* Add Playwright trace control to avoid unnecessary screenshots and getting trace for failed scenario
* Add logging for better debugging
* Add reporting capabilities to external services for example
* Add documentation generation (scenario, how-to, etc.)


## Installation

```
uv sync
```

## Usage

```
behave -f html-pretty -o behave-report.html
```
