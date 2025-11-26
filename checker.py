print("Script is running!")

# NIST Password Strength Tool with RockYou check
# --------------------------------------------

def load_wordlist(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return set(line.strip() for line in f)
    except FileNotFoundError:
        print(f"[!] Error: File '{filename}' not found.")
        return set()


common_passwords = load_wordlist("common.txt")
leaked_passwords = load_wordlist("leaked.txt")

# Load RockYou breached passwords
try:
    with open("rockyou.txt", "r", errors="ignore", encoding="utf-8") as f:
        rockyou_passwords = set(line.strip() for line in f)
except FileNotFoundError:
    print("[!] Error: File 'rockyou.txt' not found.")
    rockyou_passwords = set()


def check_password_strength(password):
    issues = []

    if len(password) < 8:
        issues.append("❌ Password is less than 8 characters (NIST requirement)")

    if password.lower() in common_passwords:
        issues.append("❌ Password is very common (Weak Dictionary)")

    if password.lower() in leaked_passwords:
        issues.append("❌ Password found in leaked list (Leaked)")

    if password.isdigit():
        issues.append("❌ Password contains only digits (Weak Pattern)")

    if password.isalpha():
        issues.append("❌ Password contains only letters (Weak Pattern)")

    if password.lower() == password:
        issues.append("❌ Password has no uppercase letters (Weak Mix)")

    if password.upper() == password:
        issues.append("❌ Password has no lowercase letters (Weak Mix)")

    if password in rockyou_passwords:
        issues.append("⚠️ Password found in RockYou leaked list!")

    if not issues:
        return ["✅ Password is strong and meets NIST standards"]

    return issues


while True:
    password = input("\nEnter password to check (or type exit to quit): ")

    if password.lower() == "exit":
        print("Exiting...")
        break

    results = check_password_strength(password)

    print("\n--- Results ---")
    for r in results:
        print(r)
