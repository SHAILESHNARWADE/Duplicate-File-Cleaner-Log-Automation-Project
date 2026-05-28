import subprocess

# Start Streamlit
subprocess.Popen(["python", "-m", "streamlit", "run", "app.py"])

# Start Scheduler
subprocess.Popen(["python", "scheduler.py"])

print("Both Streamlit and Scheduler started")

