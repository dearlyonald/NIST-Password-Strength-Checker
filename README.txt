## NIST PASSWORD STRENGTH CHECKER WITH ROCKYOU BREACH CHECK

Author: Wael Qumayi – Cybersecurity student / Developer

Language: Python 3.x

---

## OVERVIEW

This tool checks the strength of a password based on NIST guidelines and multiple security lists.
It analyzes password length, character mix, common password usage, leaked password exposure, and the RockYou breached database.

---

## FEATURES

* NIST Compliant password validation
* Detects common passwords (common.txt)
* Detects leaked passwords (leaked.txt)
* Detects RockYou breached passwords (rockyou.txt)
* Checks for uppercase / lowercase usage
* Detects weak patterns (only digits / only letters)
* Interactive command-line interface
* No external libraries required

---

## REQUIREMENTS

* Python 3.6 or higher
* Files required in the same directory:

  * common.txt
  * leaked.txt
  * rockyou.txt (recommended)

Due to its large size, rockyou.txt is not included in the repository.
You can safely download it here: RockYou Wordlist
GitHub - RykerWilder/rockyou.txt: rockyou.txt the famous wordlist
---

## INSTALLATION

1. Make sure Python is installed (python.org)
2. Place checker.py and all text files in the same folder
3. Run the script using:

   python checker.py

---

## USAGE

After running the script, you will be prompted to enter a password.

Example:

Enter password to check (or type exit to quit): 123456

--- Results ---
❌ Password is less than 8 characters (NIST requirement)
❌ Password is very common (Weak Dictionary)
❌ Password contains only digits (Weak Pattern)
⚠️ Password found in RockYou leaked list!

Type "exit" at any time to close the program.

---

## NOTES

* Ensure your terminal supports UTF-8 to display symbols correctly.
* You may use smaller versions of wordlists for testing.
* Large files such as rockyou.txt may take several seconds to load.

---

## LICENSE

This project is open-source. Attribution to Wael Qumayi is appreciated
---
