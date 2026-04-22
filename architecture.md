# Project Architecture
---

Goal - Develop a DeepAgent pipeline that:
1. takes a users resume as input (goal jobs as well?)
- main.py
- takes in a pdf document & utlizes pypdf library for parsing
2. scrapes users resume for keywords ("python", "aws", etc.)
- scape.py
- find important words/buzzwords in users resume that make them stand out
3. finds strengths out of keywords
- strengths.py
- determine what the users strengths are based on research, correlate to job titles
4. searches job boards across the internet (linkedin, indeed, etc.)
- search.py
- scrapes common job boards for different roles, saves role as json with title, des, etc.
5. scores jobs on each job board relative to resume
- score.py
- compares users skillset to job requirements + preferred skills
6. outputs jobs that recieve a score above a certain threshold (75/100?)
- outputs.py
- outputs a md file with a list of jobs, say 10-15 (in future user could set this number!)