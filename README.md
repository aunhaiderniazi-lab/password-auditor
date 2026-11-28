# Password Strength Auditor

A password strength checker written in Python. The scoring logic uses only the
standard library, and a Streamlit web page shows the result.

**Author:** Aun Haider Niazi, BS Information Engineering Technology, Foundation University Islamabad (FUSST)

## Features
- Scores a password from **0 (Very Weak)** to **4 (Very Strong)**
- Estimates **entropy** in bits from length and character variety
- Detects **common passwords**, including leetspeak swaps (`P@ssw0rd` counts as `password`)
- Flags **repeated characters** (`aaa`, `111`) and **sequences** (`abc`, `987`)
- Gives specific suggestions to improve the password
- Dark-mode Streamlit interface with a show/hide toggle
- Passwords are never stored or printed

## Project Structure
```
strength.py        scoring logic (analyze function)
app.py             Streamlit web interface
test_strength.py   pytest unit tests
requirements.txt   dependencies
```

## Setup
```bash
pip install -r requirements.txt
```

## Run the Tests
```bash
pytest -v
```

## Run the App
```bash
streamlit run app.py
```
Open the address shown in the terminal (usually `http://localhost:8501`).

## Scoring Rules
1. **Entropy estimate:** `length x log2(pool size)`, where the pool is the sum of the character classes present (26 lowercase, 26 uppercase, 10 digits, 33 symbols).
2. **Base score from entropy:**

   | Entropy (bits) | Score | Label |
   |---|---|---|
   | under 28 | 0 | Very Weak |
   | 28 to 35 | 1 | Weak |
   | 36 to 59 | 2 | Fair |
   | 60 to 79 | 3 | Strong |
   | 80 or more | 4 | Very Strong |

3. **Common password:** if the password (case-insensitive, leetspeak undone) is in the built-in list, the score is forced to 0.
4. **Repeats or sequences:** a run of 3+ identical characters or 3+ consecutive characters caps the score at 2.
5. The score is always between 0 and 4.

## Limitations
The entropy formula is an **estimate**. It assumes each character is chosen at random from its class. Real passwords are often predictable, using words, names or patterns. The common-password list and the pattern checks exist to catch what the formula misses. The built-in list is short, so a real tool would use a much larger breach list.

## Example Results

| Password | Score | Label |
|---|---|---|
| `P@ssw0rd` | 0 | Very Weak |
| `Zq7!aaaRt9#Lm2$` | 2 | Fair |
| `Kd8#mP2v` | 2 | Fair |
| `correct-horse-battery-staple-99!` | 4 | Very Strong |
