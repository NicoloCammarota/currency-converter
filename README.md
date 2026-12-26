# Currency Converter (CLI)

Built as a portfolio practice project.

A simple Python command-line tool that converts an amount from one currency to another using live exchange rates.

## Features

- Interactive prompts for source currency, target currency, and amount
- Validation for supported currency codes
- Rejects conversion when source and target currencies are the same
- Amount validation (numeric input, minimum `0.1`)
- Live rates via the [Frankfurter API](https://www.frankfurter.app/) (no API key required)
- Basic error handling for network/HTTP failures and unexpected API responses
- Prints the converted amount and the unit exchange rate

## Supported currencies

`USD`, `EUR`, `GBP`, `JPY`, `CHF`

## Requirements

- Python 3.x
- [`requests`](https://requests.readthedocs.io/)

## Setup

```bash
pip install requests
```

## Run

From the project folder (use your real filename if different):

```bash
python main.py
```

If `python` is not found:

```bash
python3 main.py
```

## Example

```text
Inserisci la valuta da convertire (es. USD, EUR):
EUR
Inserisci la valuta di arrivo (es. USD, EUR):
USD
inserisci l'importo da convertire:
100
100.0 EUR equivalgono a …. USD.
Tasso di conversione: 1 EUR = …. USD.
```

## API

Rates come from Frankfurter’s `latest` endpoint (`https://api.frankfurter.app/latest`), with `from`, `to`, and `amount` as query parameters.

## Notes

- Internet connection is required.
- Prompts are currently in Italian; feel free to localize them.

## What I learned

- Structuring a small CLI program with clear steps: validate input, call an API, then display results
- Using functions to keep validation separate from the main flow
- Controlling loops with break / continue and nesting conditions in the right order
- Handling bad user input with try / except (ValueError for amounts)
- Calling a REST API with requests, query parameters, raise_for_status(), and parsing JSON
- Distinguishing converted amount vs unit exchange rate in the output
- Defensive checks for real-world cases (same currency, network errors, missing keys in the response)
- Writing a short project README so others can run the tool quickly
