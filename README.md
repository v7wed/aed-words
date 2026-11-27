# aed-words

A command-line tool that writes a UAE dirham (AED) amount in grammatically correct Arabic words. Useful for invoices, cheques, receipts and other financial documents.

```
$ uv run aed-words 125.50
مئة وخمسة وعشرون درهمًا وخمسون فلسًا
```

This is a personal demo project. It has no CI and no release process, and it is not published on PyPI. You are welcome to use it, copy it, or adapt it for other Arabic currencies in your own projects.

## What it handles

- **Number agreement for the currency word:** درهم واحد، درهمان، ثلاثة دراهم، أحد عشر درهمًا، مئة درهم. The same rules apply to fils.
- **Modern spelling:** مئة, مئتان, ثلاثمئة, و attached to the next word, and tanween on the accusative (درهمًا).
- **Input formats:** `125`, `125.5`, `125.50` and `1,250.50`.
- **Strict validation:** negatives, more than two decimal places, non-numbers and amounts that are too large are rejected with an error and exit code 2. Nothing is silently rounded or truncated.

## Run it

Requires Python 3.14+ and [uv](https://docs.astral.sh/uv/).

```
git clone https://github.com/v7wed/aed-words.git
cd aed-words
uv run aed-words 125.50
```

Run the tests:

```
uv run pytest
```

## Known limitations

- AED only (dirhams and fils). Other Arabic currencies need their own noun table.
- Amounts from 0 to 999,999,999.99.
- Western digits only. Arabic-Indic digits (١٢٥٫٥٠) are not accepted.
- One spelling style: مئة, not مائة.
- No cheque-style wrapper such as "فقط … لا غير".
- Tested on Linux only.

## Author

Ahmed Mohamed ([LinkedIn](https://www.linkedin.com/in/v7wed/))

## License

[MIT](LICENSE). Free for personal and commercial use.
