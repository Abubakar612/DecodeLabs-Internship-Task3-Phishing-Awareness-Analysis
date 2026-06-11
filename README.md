# DecodeLabs Internship Task 3 - Phishing Awareness Analysis

## Overview
This project is developed as part of the DecodeLabs Cyber Security Internship Program.

The Phishing Awareness Analyzer is a Python-based tool that analyzes emails or messages and identifies possible phishing attempts using red flags, suspicious keywords, sender checks, URL checks, and risk scoring.

## Features
- Takes sender email, subject, and message input from user
- Detects urgency-based phishing words
- Detects sensitive information requests
- Checks suspicious sender domains
- Detects unsafe links and URL shorteners
- Identifies risky attachment extensions
- Generates phishing risk score
- Classifies message as Safe, Suspicious, or Malicious
- Provides recommended action

## Technologies Used
- Python 3
- Regex
- urllib.parse

## How to Run

```bash
python phishing_analyzer.py
