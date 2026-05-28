# Duplicate File Cleaner & Log Automation System

# Overview

A Python-based automation tool that detects and removes duplicate files using MD5 checksum hashing, maintains execution logs, sends automated email reports, and provides a Streamlit-based UI with scheduled background execution.

This project demonstrates automation, file handling, scheduling, and system-level Python scripting.


# Key Features

- Detect duplicate files using MD5 hashing (`hashlib`)
- Automated scheduled execution using `schedule`
- Detailed logging with timestamps (`logging module`)
- Email automation using SMTP (Gmail)
- Interactive Streamlit UI dashboard
- Concurrent execution using `subprocess`

# System Architecture

Streamlit UI (app.py)
        ↓
Scheduler (scheduler.py)
        ↓
Core Logic (duplicate.py)
        ↓
Checksum Detection (MD5)
        ↓
Delete Duplicates
        ↓
Logging (logs.txt)
        ↓
Email Report (SMTP)

# Why This Project Is Useful

In real-world systems, duplicate files waste storage space, reduce system performance, and create data management issues. Manually identifying duplicates in large directories is time-consuming and error-prone.

# This project automates the entire process by:

- Saving storage space by removing redundant files
- Ensuring data cleanliness using checksum-based detection
- Reducing manual effort through automation
- Providing execution logs for tracking and audit purposes
- Enabling automated reporting via email for monitoring



Run Project using Following Command :
# python run_all.py