import re
from urllib.parse import urlparse

print("=== DecodeLabs Project 3: Phishing Awareness Analyzer ===\n")

sender = input("Enter sender email: ")
subject = input("Enter email/message subject: ")

print("\nPaste the email/message body below:")
message = input("> ")

red_flags = []
risk_score = 0

# Combine all text for analysis
text = (sender + " " + subject + " " + message).lower()

# Suspicious keywords
urgent_words = ["urgent", "immediately", "verify now", "limited time", "within 24 hours", "account locked"]
sensitive_words = ["password", "otp", "pin", "bank", "credit card", "login", "verify", "update billing"]
fear_words = ["suspended", "blocked", "terminated", "legal action", "unauthorized"]
reward_words = ["winner", "prize", "free gift", "claim now", "lottery"]

# Check urgency
if any(word in text for word in urgent_words):
    red_flags.append("Urgency detected: Message creates pressure to act quickly.")
    risk_score += 2

# Check sensitive information request
if any(word in text for word in sensitive_words):
    red_flags.append("Sensitive information requested: Password, OTP, banking, or login details mentioned.")
    risk_score += 3

# Check fear language
if any(word in text for word in fear_words):
    red_flags.append("Fear-based language detected: Message threatens account block/suspension/legal action.")
    risk_score += 2

# Check reward/greed language
if any(word in text for word in reward_words):
    red_flags.append("Reward/greed trigger detected: Message offers prize, gift, or claim.")
    risk_score += 2

# Check sender email domain
if "@" in sender:
    domain = sender.split("@")[-1].lower()

    suspicious_domains = ["gmail.com", "yahoo.com", "hotmail.com", "outlook.com"]
    if domain in suspicious_domains:
        red_flags.append("Sender uses a public email domain instead of an official company domain.")
        risk_score += 2

    if "-" in domain:
        red_flags.append("Sender domain contains hyphen, which may indicate a fake/lookalike domain.")
        risk_score += 1

    if domain.count(".") >= 3:
        red_flags.append("Sender domain has too many subdomains, which may hide the real domain.")
        risk_score += 2
else:
    red_flags.append("Invalid sender email format.")
    risk_score += 2

# Extract URLs
urls = re.findall(r'https?://[^\s]+|www\.[^\s]+', message)

for url in urls:
    clean_url = url if url.startswith("http") else "http://" + url
    parsed = urlparse(clean_url)
    url_domain = parsed.netloc.lower()

    red_flags.append(f"Link found: {url}")
    risk_score += 1

    if not clean_url.startswith("https://"):
        red_flags.append("Link is not using HTTPS.")
        risk_score += 2

    if "bit.ly" in url_domain or "tinyurl" in url_domain or "t.co" in url_domain:
        red_flags.append("URL shortener detected. Real destination is hidden.")
        risk_score += 3

    if "-" in url_domain:
        red_flags.append("Link domain contains hyphen, common in fake login pages.")
        risk_score += 1

    if url_domain.count(".") >= 3:
        red_flags.append("Nested subdomain detected. Real domain may be hidden.")
        risk_score += 2

# Check attachments
dangerous_extensions = [".exe", ".zip", ".scr", ".js", ".html", ".iso"]
if any(ext in text for ext in dangerous_extensions):
    red_flags.append("Dangerous attachment type detected such as .exe, .zip, .js, .html, or .iso.")
    risk_score += 3

# Final classification
if risk_score >= 8:
    classification = "Malicious"
    action = "Block and Escalate"
elif risk_score >= 4:
    classification = "Suspicious"
    action = "Warn User and Verify"
else:
    classification = "Safe"
    action = "Close"

print("\n========== PHISHING ANALYSIS REPORT ==========")
print("Sender:", sender)
print("Subject:", subject)
print("Risk Score:", risk_score)
print("Classification:", classification)
print("Recommended Action:", action)

print("\nRed Flags Found:")
if red_flags:
    for i, flag in enumerate(red_flags, 1):
        print(f"{i}. {flag}")
else:
    print("No major phishing red flags found.")

print("\nWhy this message may be unsafe:")
if classification == "Malicious":
    print("This message contains multiple phishing indicators such as urgency, suspicious links, sensitive data requests, or unsafe sender behavior.")
elif classification == "Suspicious":
    print("This message has some warning signs. The user should verify it through an official channel before taking action.")
else:
    print("No strong phishing indicators were detected, but the message should still be reviewed carefully.")

print("\nGolden Rule: Pause, Verify, Report.")