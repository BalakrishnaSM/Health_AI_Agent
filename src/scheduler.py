import time
import schedule
import subprocess


def run_agent():
    print("Running weekly project health report...")

    subprocess.run(["python", "src/main.py"])


schedule.every().monday.at("09:00").do(run_agent)

print("Scheduler Started...")

while True:
    schedule.run_pending()
    time.sleep(60)