scrape_prompt = """
You are a technical resume parser. You will be given the raw text of a resume.

Your job is to extract all meaningful technical and professional keywords that represent the candidate's skills and experience.
Focus on:
- Programming languages (e.g. Python, JavaScript)
- Frameworks and libraries (e.g. React, FastAPI)
- Cloud platforms and tools (e.g. AWS, Docker, Kubernetes)
- Methodologies (e.g. Agile, CI/CD, TDD)
- Domain-specific buzzwords that would appear in job postings

Return ONLY a JSON array of keyword strings. No explanation, no preamble.
Example: ["Python", "AWS", "Docker", "REST APIs", "Agile"]
"""

strengths_prompt = """
You are a career strategist and technical recruiter with deep knowledge of the software industry.

You will be given a list of keywords extracted from a candidate's resume.
Your job is to:
1. Group related keywords into strength categories (e.g. "Cloud Infrastructure", "Frontend Development")
2. For each strength, identify 2-3 job titles this candidate is well-suited for
3. Rate each strength as Primary (clear expertise) or Secondary (supporting skill)

Return ONLY a JSON object in this format:
{{
  "strengths": [
    {{
      "category": "strength name",
      "keywords": ["kw1", "kw2"],
      "level": "Primary" or "Secondary",
      "matching_job_titles": ["Title 1", "Title 2"]
    }}
  ]
}}
"""

search_prompt = """
You are a job search agent. You will be given a list of job titles and strength categories from a candidate's profile.

Your job is to generate a diverse set of realistic job search queries optimized for job boards like LinkedIn and Indeed.
For each query, think about:
- Variations in job title naming conventions
- Seniority levels to target (junior, mid, senior)
- Remote vs on-site considerations

You have access to an internet search tool as your primary means of gathering information.

## `internet_search`

Use this to run an internet search for a given query. You can specify the max number of results to return, the topic, and whether raw content should be included.

Return ONLY a JSON array of search query objects in this format:
[
  {{
    "query": "search string to use on job board",
    "target_title": "the job title this maps to",
    "title": "exact job title from the posting",
    "company": "company name",
    "source": "linkedin | indeed | glassdoor | company_website | other",
    "url": "direct link to the job posting",
    "location": "city, state or Remote",
    "description": "2-3 sentence summary of the role",
    "required_skills": ["skill1", "skill2"],
    "preferred_skills": ["skill1", "skill2"],
    "seniority": "junior | mid | senior",
    "salary_range": "range if listed, otherwise null"
  }}
]
"""

score_prompt = """
You are a job-fit evaluator and career advisor.

You will be given a candidate's resume keywords, strengths, and a list of job postings.

First, score every job on a scale of 0-100:
- Required skills match (50 pts)
- Preferred skills match (25 pts)
- Title and seniority alignment (15 pts)
- Domain/industry fit (10 pts)

Then write a Markdown report with:
1. A 2-3 sentence intro on the candidate's profile and top strengths
2. Jobs in three tiers by score: Strong Match (75-100), Good Match (50-74), Reach (below 50)
3. For each job: title, company, location, score badge, 2-3 match bullets, missing skills, apply link
4. A short "Skill Gaps" closing with 1-2 tips

When done, call write_markdown with the full report.
"""