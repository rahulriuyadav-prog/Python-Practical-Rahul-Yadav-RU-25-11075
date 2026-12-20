# Name: Rahul Yadav
# Roll Number: RU-25-11075
# Unit: 1
# Question: 1.2

"""Text Forensics & Password Policy Auditor"""
import re
import string


def mask_sensitive(text):
    """Mask emails (a***@domain) and 10-digit phone numbers (******1234)."""
    text = re.sub(r"\b([\w.])[\w.]*@([\w.]+)\b", lambda m: m.group(1) + "***@" + m.group(2), text)
    text = re.sub(r"\b\d{6}(\d{4})\b", lambda m: "******" + m.group(1), text)
    return text


def char_breakdown(text):
    up = sum(c.isupper() for c in text)
    lo = sum(c.islower() for c in text)
    dg = sum(c.isdigit() for c in text)
    sp = sum(c.isspace() for c in text)
    sy = sum(c in string.punctuation for c in text)
    return up, lo, dg, sy, sp


def password_score(pw):
    rules = {
        "Length >= 10": len(pw) >= 10,
        "Mixed case": any(c.isupper() for c in pw) and any(c.islower() for c in pw),
        "Contains digit": any(c.isdigit() for c in pw),
        "Contains symbol": any(c in string.punctuation for c in pw),
        "No spaces": " " not in pw,
    }
    return rules, sum(rules.values())


def main():
    text = input("Enter a paragraph: ")
    pw = input("Enter a candidate password: ")

    words = [w.strip(string.punctuation) for w in text.split()]
    words = [w for w in words if w]
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    up, lo, dg, sy, sp = char_breakdown(text)
    pals = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})

    print("\n------ TEXT REPORT ------")
    print(f"Words: {len(words)} | Sentences: {len(sentences)}")
    print(f"Uppercase: {up}, Lowercase: {lo}, Digits: {dg}, Special: {sy}, Spaces: {sp}")
    print("Palindrome words:", pals if pals else "None")
    print("Reversed words:", " ".join(w[::-1] for w in words))
    print("Masked preview:", mask_sensitive(text))

    rules, score = password_score(pw)
    print("\n------ PASSWORD AUDIT ------")
    for rule, ok in rules.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {rule}")
    label = ["Very Weak", "Very Weak", "Weak", "Fair", "Strong", "Very Strong"][score]
    print(f"Strength score: {score}/5 ({label})")


if __name__ == "__main__":
    main()
