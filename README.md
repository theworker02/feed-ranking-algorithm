\# Feed Ranking Algorithm Prototype







This project is an educational prototype of a social-media-style feed ranking system.







\## Features



\- Engagement-based ranking



\- Session-level signals (fatigue detection)



\- Topic rotation to prevent repetition



\- Event-driven interaction modeling



\- FastAPI web API interface







\## Tech Stack



\- Python 3



\- FastAPI



\- Uvicorn







\## How It Works



1\. User interaction events are loaded from JSON



2\. A session object is constructed



3\. Content is ranked using multiple weighted signals



4\. Topic repetition is softly penalized



5\. Results are exposed via a REST API







\## Run Locally







```bash



pip install -r requirements.txt



uvicorn api:app --reload



Visit: 
http://127.0.0.1:8000/feed

http://127.0.0.1:8000/docs









