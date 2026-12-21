---
title: gary23w/f-ck_data_brokers
source: https://github.com/gary23w/f-ck_data_brokers
stars: 3079
category: Other
---

# gary23w/f-ck_data_brokers

- **URL**: [https://github.com/gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers)
- **Homepage**: [https://databrokers.dev](https://databrokers.dev)
- **Stars**: 3079
- **Language**: Python
- **Category**: Other
- **Topics**: ccpa, cli, data-brokers, data-deletion, gdpr, lgpd, mcp, mcp-server, opt-out, personal-data, pipeda, privacy, privacy-tools, python

## What it does
`f*ck_data_brokers.py` is a Python script that automates the process of sending opt-out and deletion requests to data brokers. It generates legal letters based on user input and tracks responses from these brokers to ensure compliance with privacy laws.

## Why it's interesting
This tool stands out because it requires no dependencies, operates entirely on the user's local machine, and provides a straightforward command-line interface for managing data deletion requests. Unlike other services, it emphasizes user control and privacy by not requiring sensitive personal information beyond the minimum necessary.

## How it works
The script retrieves a list of registered data brokers and generates personalized deletion letters based on the user's location and applicable privacy laws (e.g., CCPA, GDPR). It can send these letters via the user's email or prepare them for manual sending. The tool also includes features for tracking responses and managing follow-ups with brokers. However, it does not clarify how it handles brokers that do not respond or comply, leaving some uncertainty in its effectiveness.

## Get started in 5 minutes
1. Ensure you have Python 3.8 or newer installed.
2. Download `fuck_data_brokers.py` from the repository.
3. Open a terminal in the folder containing the script.
4. Run `python fuck_data_brokers.py` to access the menu and follow the prompts to input your information and start sending requests.

## Watch out for
The repository is relatively new (created in November 2026), so its maturity and long-term support are uncertain. Users should be cautious about the potential risks of providing their name and email to brokers, as some may not have records until a request is made. Additionally, while the tool claims to protect user data, it is essential to understand that it cannot guarantee deletion, as it relies on the brokers' responses.
