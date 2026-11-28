# Password Strength Auditor

A tool that rates how strong a password is, from 0 (very weak) to 4 (very strong), and says what to improve.

Built for my cybersecurity practice, Foundation University Islamabad (FUSST).

## How the score works

1. Estimate the entropy: length times log2 of the character pool (lowercase, uppercase, digits, symbols).
2. Turn the entropy into a base score: under 28 bits is 0, then 28-35 is 1, 36-59 is 2, 60-79 is 3, 80 or more is 4.
3. If the password is on a short built-in list of common passwords, the score is 0. Simple swaps like `P@ssw0rd` count too.
4. If the password has three or more repeated characters (`aaa`) or a run like `abc` or `987`, the score is capped at 2.

The entropy number is an estimate. It assumes random characters, which real passwords rarely are. The common-password list and the pattern checks catch some of what the estimate misses.

## Files

- `strength.py`: the scoring logic
- `app.py`: a Streamlit page
- `test_strength.py`: 10 tests
- `requirements.txt`

## Run it

```
pip install -r requirements.txt
pytest -v
streamlit run app.py
```

## Limits

- The common-password list is short (20 entries). A real tool would check a large breach list.
- The page has a show/hide checkbox. Check that the text stays when you toggle it.

## What I found hardest

[Aun: 2-3 lines in your own words.]

## Author

Aun Haider Niazi, BS Information Engineering Technology, Foundation University Islamabad (FUSST)
