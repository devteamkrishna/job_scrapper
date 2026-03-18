from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM
import serpapi
import os
import textwrap

load_dotenv()

app = FastAPI()

class JobRequest(BaseModel):
    designation: str
    location: str

@app.post("/scrape-indeed-jobs/")
def scrape_jobs(request: JobRequest):
    try:
        api_key = os.getenv("SERPAPI_API_KEY")
        if not api_key:
            raise ValueError("Missing SERPAPI_API_KEY")

        client = serpapi.Client(api_key=api_key)

        params = {
            'engine': 'google_jobs',
            'q': f"{request.designation} in {request.location}",
            'location': request.location,
            'hl': 'en',
        }

        results = client.search(params)

        if "jobs_results" not in results:
            raise ValueError("No job listings found")

        jobs = results["jobs_results"][:10] 

        raw_data = ""
        for i, job in enumerate(jobs, 1):
            title = job.get("title", "N/A")
            company = job.get("company_name", "N/A")
            location = job.get("location", "N/A")
            date = job.get("detected_extensions", {}).get("posted_at", "N/A")
            desc = job.get("description", "No description")[:500].replace("\n", " ")

            raw_data += (
                f"\nJob #{i}:\n"
                f"Title: {title}\n"
                f"Company: {company}\n"
                f"Location: {location}\n"
                f"Date Posted: {date}\n"
                f"Description: {desc}\n"
                f"{'-'*40}\n"
            )

        chunks = textwrap.wrap(raw_data, width=2000, break_long_words=False)

        llm = LLM(
            model="groq/llama3-70b-8192",
            temperature=0.5,
            max_completion_tokens=1024,
            top_p=0.9,
            stream=False,
        )

        agent = Agent(
            role="Job Summarizer",
            goal="Summarize top job listings into a useful list",
            backstory="A smart AI that summarizes job opportunities clearly.",
            llm=llm,
            verbose=True,
        )

        tasks = [
            Task(
                description=f"Summarize the following job listings. Include title, company, location, and date in bullet points:\n\n{chunk}",
                expected_output="A clean bullet list of jobs: - Title - Company - Location - Date Posted",
                agent=agent,
            ) for chunk in chunks
        ]

        crew = Crew(
            agents=[agent], 
            tasks=tasks, 
            verbose=True,
            )
        result = crew.kickoff()

        return {"result": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
