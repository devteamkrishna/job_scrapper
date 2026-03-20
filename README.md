# AutoPosting N8N - Job Automation and Skill Gap Finder

A comprehensive automation platform for job posting, skill gap analysis, and workflow management using n8n, Python, and AI agents.

## Overview

This project integrates multiple components to automate job-related tasks:

- **Job Scraping**: Extract job listings from Indeed and Google Jobs using web scraping techniques
- **Skill Gap Analysis**: Analyze resumes and job requirements to identify skill gaps
- **Social Media Posting**: Automatically generate and post content to social media platforms
- **Workflow Automation**: Use n8n for orchestrating complex automation workflows
- **AI-Powered Processing**: Leverage CrewAI agents for intelligent data processing

## Features

### Job Scraping & Analysis
- Scrape job details from Indeed using Selenium
- Search Google Jobs via SerpAPI
- Extract comprehensive job information (title, company, location, description, salary, etc.)
- AI-powered skill gap analysis between resumes and job requirements

### Automation Workflows
- n8n integration for workflow automation
- Webhook-based communication between components
- Custom workflow definitions for various automation scenarios

### Web Interfaces
- Streamlit app for social media post generation
- FastAPI backend for skill gap finder with file upload
- HTML templates for user-friendly interfaces

### Containerization
- Docker support for easy deployment
- Python virtual environment setup

## Project Structure

```
autoposting-n8n/
├── auto_post_n8n.py              # Streamlit app for social media posting
├── skill_gap_finder_fastapi.py   # FastAPI backend for skill gap analysis
├── indeed_scrapper_n8n.py        # Indeed job scraper
├── Serp_scrap_01.py              # Google Jobs scraper with AI agents
├── Dockerfile                    # Container configuration
├── requriments.txt               # Python dependencies
├── n8n/                          # n8n workflow automation platform
├── static/                       # Static web assets
├── templates/                    # HTML templates
├── *.json                        # n8n workflow definitions
└── envs/                         # Python virtual environment
```

## Installation

### Prerequisites
- Python 3.12+
- Node.js (for n8n)
- Docker (optional)
- Google Chrome (for Selenium scraping)

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd autoposting-n8n
   ```

2. **Set up Python environment**
   ```bash
   # Create virtual environment
   python -m venv envs
   source envs/bin/activate  # On Windows: envs\Scripts\activate

   # Install dependencies
   pip install -r requriments.txt
   ```

3. **Set up n8n**
   ```bash
   cd n8n
   npm install
   npm run build
   ```

4. **Environment variables**
   Create a `.env` file with required API keys:
   ```
   SERPAPI_API_KEY=your_serpapi_key
   ```

## Usage

### Running Individual Components

1. **Start n8n workflows**
   ```bash
   cd n8n
   npm start
   ```
   Access n8n editor at http://localhost:5678

2. **Run FastAPI skill gap finder**
   ```bash
   uvicorn skill_gap_finder_fastapi:app --reload
   ```
   Access at http://localhost:8000

3. **Run Streamlit social media poster**
   ```bash
   streamlit run auto_post_n8n.py
   ```

4. **Run job scrapers**
   ```bash
   python indeed_scrapper_n8n.py
   python Serp_scrap_01.py
   ```

### Docker Deployment

```bash
docker build -t autoposting-n8n .
docker run -p 8000:8000 autoposting-n8n
```

## API Endpoints

### Skill Gap Finder (FastAPI)
- `GET /` - Serve home page
- `POST /submit` - Submit resume and location for analysis
- `GET /success` - Success page

### Job Scraping (CrewAI/FastAPI)
- `POST /scrape-indeed-jobs/` - Scrape jobs by designation and location

## Dependencies

Key Python packages:
- fastapi - Web framework
- streamlit - Web app framework
- selenium - Web scraping
- beautifulsoup4 - HTML parsing
- crewai - AI agents
- serpapi - Search API client
- httpx - Async HTTP client
- pydantic - Data validation

See `requriments.txt` for complete list.

## n8n Workflows

The project includes several n8n workflow definitions:
- Auto skill gap finder workflows
- Job scraping automation
- Social media posting workflows

Import the JSON files into n8n to use these workflows.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions:
- Check the n8n documentation: https://docs.n8n.io
- Community forum: https://community.n8n.io

## Disclaimer

This project is for educational and automation purposes. Ensure compliance with website terms of service when scraping data.</content>
<parameter name="filePath">/home/anjali/Documents/PythonProjects/autoposting-n8n/README.md
