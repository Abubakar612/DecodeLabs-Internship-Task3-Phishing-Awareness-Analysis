# DecodeLabs Internship Task 3 - Phishing Awareness Analysis

## Overview
This project is developed as part of the **DecodeLabs Cyber Security Internship Program 2026**.

The **Phishing Awareness Analyzer** is a Python-based tool that analyzes emails or messages and identifies possible phishing attempts. It checks the sender email, subject, message body, suspicious keywords, unsafe links, risky domains, and dangerous attachment indicators.

The tool gives a final classification as:

- Safe
- Suspicious
- Malicious

It also provides a recommended action such as:

- Close
- Warn User and Verify
- Block and Escalate

## Features
- Takes sender email as input
- Takes email/message subject as input
- Takes message body from the user
- Detects urgency-based phishing words
- Detects sensitive information requests
- Detects fear-based language
- Detects reward/greed-based phishing triggers
- Checks public sender domains such as Gmail, Yahoo, Outlook
- Detects suspicious links
- Detects non-HTTPS URLs
- Detects URL shorteners
- Detects nested subdomains
- Detects risky attachment extensions
- Generates a phishing risk score
- Classifies the message as Safe, Suspicious, or Malicious
- Displays red flags found in the message
- Provides a clear explanation of why the message may be unsafe

## Technologies Used
- Python 3
- Regular Expressions `re`
- URL parsing using `urllib.parse`

## Project File
```text
phishing_analyzer.py
```

## How to Run

### Step 1: Open the project folder
Open the project folder in VS Code or terminal.

### Step 2: Run the Python file
```bash
python phishing_analyzer.py
```

If `python` does not work, use:

```bash
py phishing_analyzer.py
```

## Running Example

### Example Input

```text
=== DecodeLabs Project 3: Phishing Awareness Analyzer ===

Enter sender email: support@gmail.com
Enter email/message subject: URGENT Account Locked

Paste the email/message body below:
> Your account will be suspended within 24 hours. Verify your password now at http://bank-secure-login.com
```

### Example Output

```text
========== PHISHING ANALYSIS REPORT ==========
Sender: support@gmail.com
Subject: URGENT Account Locked
Risk Score: 12
Classification: Malicious
Recommended Action: Block and Escalate

Red Flags Found:
1. Urgency detected: Message creates pressure to act quickly.
2. Sensitive information requested: Password, OTP, banking, or login details mentioned.
3. Fear-based language detected: Message threatens account block/suspension/legal action.
4. Sender uses a public email domain instead of an official company domain.
5. Link found: http://bank-secure-login.com
6. Link is not using HTTPS.
7. Link domain contains hyphen, common in fake login pages.

Why this message may be unsafe:
This message contains multiple phishing indicators such as urgency, suspicious links, sensitive data requests, or unsafe sender behavior.

Golden Rule: Pause, Verify, Report.
```

## Another Safe Example

### Input

```text
Enter sender email: hr@company.com
Enter email/message subject: Meeting Schedule Update

Paste the email/message body below:
> Dear employee, your meeting has been moved to 3 PM. Please check your official calendar for details.
```

### Output

```text
Risk Score: 0
Classification: Safe
Recommended Action: Close
```

## Risk Classification Logic

```text
Risk Score 0 - 3   => Safe
Risk Score 4 - 7   => Suspicious
Risk Score 8+      => Malicious
```

## Cyber Security Concept Used
This project is based on phishing awareness and threat analysis. It follows the human firewall approach:

```text
Pause -> Verify -> Report
```

The analyzer helps users identify common phishing red flags before interacting with unsafe emails or messages.

## Author
**Muhammad Abubakar Farooq**

## Internship
**DecodeLabs Cyber Security Internship 2026**
