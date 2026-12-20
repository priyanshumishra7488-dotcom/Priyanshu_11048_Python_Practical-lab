# Name: Priyanshu MIshra | ERP: 11048 | Unit: 1 | Question: 1.2
text = input("Enter a paragraph: ")
password = input("Enter candidate password: ")

words = text.split()
sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
upper = sum(c.isupper() for c in text)
lower = sum(c.islower() for c in text)
digits = sum(c.isdigit() for c in text)
spaces = text.count(" ")
special = sum(not c.isalnum() and not c.isspace() for c in text)

print("\n--- TEXT REPORT ---")
print("Words:", len(words))
print("Sentences:", len(sentences))
print("Uppercase:", upper, "Lowercase:", lower)
print("Digits:", digits, "Special symbols:", special, "Spaces:", spaces)
print("Palindrome words:", [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()])
print("Reversed words:", [w[::-1] for w in words])

masked = text
for word in words:
    if "@" in word:
        parts = word.split("@")
        masked = masked.replace(word, parts[0][:1] + "***@" + parts[-1])
print("Masked preview:", masked[:200])

checks = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    " " not in password
]
print("\n--- PASSWORD REPORT ---")
labels = ["Length >= 10", "Mixed case", "Contains digit", "Contains symbol", "No spaces"]
for label, ok in zip(labels, checks):
    print(label + ":", "Pass" if ok else "Fail")
score = sum(checks)
print("Strength:", score, "/ 5")
