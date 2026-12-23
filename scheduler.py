import heapq, subprocess, time, os
from Job import Job

URGENT, NORMAL, LOW = 0, 1, 2
  
jobs = []

def add_job(job_instance):
    heapq.heappush(jobs, (time.time() + job_instance.delay, job_instance.priority, job_instance.sequence, job_instance))

project_job = Job("news", ["python","C:/Users/Khuba/OneDrive/Desktop/News-Sentiment-Analysis/project.py"], 5, URGENT, 0,"WAITING")
echo = Job("hello", ["python", "-c", "print('hi from the scheduler')"], 2, NORMAL, 1 ,"WAITING")
add_job(project_job)
add_job(echo)

while jobs:
    run_at, priority, seq, job = jobs[0]
    if time.time() < run_at:
        time.sleep(0.5)                    
        continue
    heapq.heappop(jobs)
    print(f"Running {job.name}...")
    job.status = "RUNNING"
    folder = os.path.dirname(job.command[-1]) or None   # the folder the script lives in
    result = subprocess.run(job.command, cwd=folder) # run
    print(f"{job.name} finished with code {result.returncode}")
    if (result.returncode != 0):
        job.status = "FAILED"
    else:
        job.status = "DONE"