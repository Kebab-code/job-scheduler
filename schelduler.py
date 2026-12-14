import heapq, subprocess, time, os

jobs = []   # a heap of (run_at_time, job_name, command), soonest first

def add_job(name, command, delay_seconds):
    heapq.heappush(jobs, (time.time() + delay_seconds, name, command))

add_job("news", ["python","C:/Users/Khuba/OneDrive/Desktop/News-Sentiment-Analysis/project.py"], 5)    # run in 5 seconds
add_job("hello", ["python", "-c", "print('hi from the scheduler')"], 2)

while jobs:
    run_at, name, command = jobs[0]          # peek at the soonest job
    if time.time() < run_at:
        time.sleep(0.5)                      # not due yet, wait a bit
        continue
    heapq.heappop(jobs)
    print(f"Running {name}...")
    folder = os.path.dirname(command[-1]) or None   # the folder the script lives in
    result = subprocess.run(command, cwd=folder) # run
    print(f"{name} finished with code {result.returncode}")