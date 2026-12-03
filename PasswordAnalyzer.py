
import hashlib
import re
import tkinter as tk
from tkinter import messagebox, simpledialog
import urllib.error
import urllib.request

# Tuple: Immutable allowed special characters
SPECIAL_CHARS = ("!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+")

# Tuple: Ordered thresholds mapping minimum score to a strength rating
STRENGTH_LEVELS = (
    (8, "Very Strong"),
    (6, "Strong"),
    (4, "Moderate"),
    (2, "Weak"),
    (0, "Very Weak"),
)

# Set: O(1) instant lookup for common dictionary attack targets
COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123", "monkey",
    "letmein", "dragon", "111111", "baseball", "iloveyou", "trustno1",
    "sunshine", "master", "welcome", "shadow", "ashley", "football",
    "admin", "password1", "qwerty123"
}

# Set: Predictable keyboard walk substrings
KEYBOARD_WALKS = {
    "qwerty", "asdfgh", "zxcvbn", "12345", "23456", "34567",
    "45678", "56789", "09876", "98765", "qazwsx"
}

def _normalize_leetspeak(password: str) -> str:
    """Replaces common leetspeak characters to catch disguised dictionary words."""
    leet_map = str.maketrans({"@": "a", "4": "a", "3": "e", "1": "i", "!": "i", "0": "o", "$": "s", "5": "s", "7": "t"})
    return password.lower().translate(leet_map)

def check_pwned_api(password: str) -> int:
    """
    Safely checks the Have I Been Pwned API using k-anonymity.
    Returns the number of times the password appeared in known data breaches.
    """
    sha1_hash = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix, suffix = sha1_hash[:5], sha1_hash[5:]

    url = f"https://pwnedpasswords.com{prefix}"
    req = urllib.request.Request(url, headers={"User-Agent": "Python-Password-Analyzer"})

    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            hashes = response.read().decode("utf-8").splitlines()

        for line in hashes:
            returned_suffix, count = line.split(":")
            if returned_suffix == suffix:
                return int(count)
        return 0

    except urllib.error.URLError:
        return -1

# Dictionary: Positive complexity checks and point values
POSITIVE_RULES = {
    "Increase length to at least 8 characters.": {
        "check": lambda p: len(p) >= 8,
        "points": 2,
    },
    "Use 12 or more characters to resist brute-force attacks.": {
        "check": lambda p: len(p) >= 12,
        "points": 2,
    },
    "Use 16 or more characters for maximum entropy.": {
        "check": lambda p: len(p) >= 16,
        "points": 1,
    },
    "Include uppercase letters (A-Z).": {
        "check": lambda p: bool(re.search(r"[A-Z]", p)),
        "points": 1,
    },
    "Include lowercase letters (a-z).": {
        "check": lambda p: bool(re.search(r"[a-z]", p)),
        "points": 1,
    },
    "Include numbers (0-9).": {
        "check": lambda p: bool(re.search(r"\d", p)),
        "points": 1,
    },
    "Include special characters (e.g., !, @, #, $).": {
        "check": lambda p: any(c in SPECIAL_CHARS for c in p),
        "points": 2,
    },
}

# Dictionary: Known attack pattern detectors and point deductions
ATTACK_PENALTIES = {
    "Dictionary Attack Risk: Matches a commonly leaked password.": {
        "detect": lambda p: p.lower() in COMMON_PASSWORDS,
        "penalty": 5,
    },
    "Substring Dictionary Risk: Contains a common base word.": {
        "detect": lambda p: any(word in p.lower() for word in COMMON_PASSWORDS if len(word) >= 5),
        "penalty": 3,
    },
    "Keyboard Walk Risk: Contains a predictable keyboard sequence.": {
        "detect": lambda p: any(walk in p.lower() for walk in KEYBOARD_WALKS),
        "penalty": 3,
    },
    "Repetition Attack Risk: Contains 3 or more repeated characters in a row.": {
        "detect": lambda p: bool(re.search(r"(.)\1{2,}", p)),
        "penalty": 2,
    },
    "Year/Date Pattern Risk: Ends with a common year pattern (1900-2099).": {
        "detect": lambda p: bool(re.search(r"(19|20)\d{2}$", p)),
        "penalty": 2,
    },
    "Predictable Leetspeak Risk: Relies on basic symbol swaps (e.g., 'P@ssw0rd').": {
        "detect": lambda p: _normalize_leetspeak(p) in COMMON_PASSWORDS,
        "penalty": 4,
    },
}

def analyze_password(password: str) -> dict:
    score = 0
    max_score = sum(rule["points"] for rule in POSITIVE_RULES.values())
    suggestions = []
    vulnerabilities = []

    # 1. Evaluate positive complexity rules
    for tip, rule in POSITIVE_RULES.items():
        if rule["check"](password):
            score += rule["points"]
        else:
            suggestions.append(tip)

    # 2. Check against local attack patterns
    for warning, attack in ATTACK_PENALTIES.items():
        if attack["detect"](password):
            score -= attack["penalty"]
            vulnerabilities.append(warning)

    # 3. Check against Live Breach API
    breach_count = check_pwned_api(password)
    if breach_count > 0:
        score -= 6
        vulnerabilities.append(
            f"Live Breach Alert: Found {breach_count:,} times in real-world data breaches!"
        )
    elif breach_count == -1:
        suggestions.append("Note: Live breach check skipped (network unreachable).")

    # Clamp score between 0 and max_score
    final_score = max(0, min(score, max_score))
    strength = next(label for min_score, label in STRENGTH_LEVELS if final_score >= min_score)

    return {
        "strength": strength,
        "score": f"{final_score}/{max_score}",
        "vulnerabilities": vulnerabilities,
        "suggestions": suggestions,
    }

def main():
    # Initialize Tkinter and hide the empty root window
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)  # Ensure modals pop up in front of other windows

    while True:
        # 1. Pop-out Input Modal (masked with *)
        password = simpledialog.askstring(
            title="Password Strength Analyzer",
            prompt="Enter a password to evaluate (input is hidden):",
            show="*",
            parent=root,
        )

        # User clicked 'Cancel' or closed the modal window
        if password is None:
            break

        # Handle empty submission
        if not password.strip():
            messagebox.showwarning(
                title="Empty Input",
                message="Password cannot be empty. Please enter a password.",
                parent=root,
            )
            continue

        # 2. Run evaluation
        report = analyze_password(password)

        # 3. Format report text for the Results Modal
        lines = [
            f"Strength Rating: {report['strength']} ({report['score']})",
            "-" * 40,
        ]

        if report["vulnerabilities"]:
            lines.append("\nVULNERABILITIES DETECTED:")
            for v in report["vulnerabilities"]:
                lines.append(f"• {v}")

        if report["suggestions"]:
            lines.append("\nSUGGESTED IMPROVEMENTS:")
            for s in report["suggestions"]:
                lines.append(f"• {s}")

        if not report["vulnerabilities"] and not report["suggestions"]:
            lines.append("\n✓ Excellent! No weaknesses or breaches detected.")

        lines.append("\n" + "-" * 40)
        lines.append("Would you like to test another password?")

        # 4. Pop-out Results & Replay Modal (Yes = Loop again, No = Exit)
        test_again = messagebox.askyesno(
            title="Password Analysis Report",
            message="\n".join(lines),
            parent=root,
        )

        if not test_again:
            break

    root.destroy()

if __name__ == "__main__":
    main()
