# CYB333 Final Password Analyzer

This final script is a python-based strength analyzer with a simple graphical interface.  Not only does it evaluate passwords against known attack patterns, but also against common complexity rules and live breach data from the API - Have I Been Pwned.

## Features

** Strength Scoring ** 
  - This feature rates the input password from very weak to very strong based on the passwords length, character variety and the calculated randomness of the password entered.
    
** Attack Pattern Detection ** 
  - Common/Dictionary passwords
  - Keyboard walks
  - Character repetition
  - Year/date patterns
  - Basic character substitutions
  
** Live Breach Checking **
  - This live breach checking utilizes the API from Have I Been Pwned and transmits only the first 5 characters of the hash
    
** Actionable Feedback **
  - After the password is analyzed, the GUI will list out specific vulnerabilities and improvement suggestions
    
** Simple GUI **
  - Simple popout GUI (modal) that masks password input and then shows results in a clean dialog

## Requirements

- Python 3.7+
- Standard libraries (tkinter, hashlib, re, urllib)
  
    **** Note **** Tkinter, while included in most Python installations may need to be loaded separately on Linux systems.  If needed utilize preferred installation method and reference _python3-tk_.

## Installation

1. To utilize the script you can either clone the repository to your local instance or simply download the script file.
2. No additional steps or packages are needed in order to complete the use of the script.

## Usage

Run the script:

```bash
python PasswordAnalyzer.py
```

1. A dialog will appear asking you to enter a password (input is hidden)
2. The tool analyzes the password and displays:
   - Strength rating and score
   - Detected vulnerabilities
   - Suggested improvements
3. Choose whether to test another password or exit

## How the Scoring Works

| Criteria                        | Points |
|--------------------------------|--------|
| Length ≥ 8 characters          | +2     |
| Length ≥ 12 characters         | +2     |
| Length ≥ 16 characters         | +1     |
| Contains uppercase letters     | +1     |
| Contains lowercase letters     | +1     |
| Contains numbers               | +1     |
| Contains special characters    | +2     |

**Penalties** 

The following applies penalties for:
- Exact matches to common passwords
- Substring matches of common words
- Keyboard patterns
- Repeated characters
- Year patterns (e.g., ending in `2024`)
- Leetspeak versions of common passwords
- Appearances in known data breaches

## Privacy

- Passwords are **never** sent in full to any external service.
- Only the first 5 characters of the SHA-1 hash are transmitted to the Have I Been Pwned API (k-anonymity model).
- All analysis except the optional breach check happens locally.

## Example Output
```
Strength Rating: Moderate (5/10)
----------------------------------------

VULNERABILITIES DETECTED:
Keyboard Walk Risk: Contains a predictable keyboard sequence.
- Year/Date Pattern Risk: Ends with a common year pattern (1900-2099).

SUGGESTED IMPROVEMENTS:
- Use 12 or more characters to resist brute-force attacks.
- Include special characters (e.g., !, @, #, $).
```
