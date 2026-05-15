# Briefly

Briefly is an AI-powered personalized news and blog aggregation platform designed to reduce information overload by collecting articles from user-defined sources, ranking them based on relevance and importance, and generating concise summaries tailored to the user's interests.

The long-term vision for Briefly is to function as a personal AI research assistant that continuously monitors trusted sources, identifies the most important updates, and delivers them in a clean mobile-friendly experience.

> Project Status: Early Development / MVP Planning  
> This project is currently in the initial development phase. The current focus is building the backend ingestion pipeline, article processing workflow, and AI ranking system before developing the mobile application.

---

## Goals

- Aggregate articles from blogs and RSS feeds
- Detect and store newly published content
- Rank articles using LLM-based relevance scoring
- Generate concise AI summaries and key takeaways
- Provide a mobile-friendly reading experience
- Track read/unread article state
- Allow users to customize sources and ranking prompts

---

## Planned Features

### Content Ingestion
- RSS feed monitoring
- Scheduled article scanning
- Duplicate detection
- Article metadata extraction

### AI Processing
- Relevance scoring
- Importance ranking
- Personalized summarization
- Topic tagging
- Key takeaway extraction

### User Experience
- Ranked article feed
- Read/unread tracking
- Mobile-friendly interface
- Full article view
- Summary view
- Source management

### Future Ideas
- Push notifications for high-priority articles
- Audio summaries
- Feedback-based recommendation tuning
- Multi-device sync
- Search across historical summaries
- Export to Markdown, Obsidian, or Notion
- Native iPhone application

---

## Architecture (Planned)

```text
RSS Sources
    ↓
Feed Scanner
    ↓
Article Database
    ↓
LLM Processing Pipeline
    ↓
Ranking + Summarization
    ↓
Web API
    ↓
Mobile / Web Client
```

---

## Technology Stack (Initial)

### Backend
- Python
- FastAPI
- SQLite (initially)
- feedparser
- BeautifulSoup4

### AI
- OpenAI API (initially)
- Future support for local/self-hosted models

### Frontend
- Responsive web interface
- Planned SwiftUI iPhone app

### Infrastructure
- Local development initially
- Future cloud deployment

---

## Project Structure

```text
briefly/
├── data/
├── backend/
│   ├── app/
│   ├── scripts/
│   └── tests/
└── frontend/
```

---

## Feed Configuration

Initial RSS and blog sources are currently stored in:

```text
backend/app/feeds.txt
```

These public feeds are being used during early MVP development and testing.  
In future versions, feed management will likely move into the application database and user interface.

---

## Current Development Priorities

### Phase 1 - MVP Backend
- [ ] RSS feed ingestion
- [ ] SQLite database setup
- [ ] New article detection
- [ ] LLM summarization pipeline
- [ ] Ranking and scoring
- [ ] Markdown digest generation

### Phase 2 - Web Interface
- [ ] Basic article dashboard
- [ ] Read/unread tracking
- [ ] Summary view
- [ ] Source management UI

### Phase 3 - Mobile Experience
- [ ] Mobile-friendly web app
- [ ] Native iPhone app
- [ ] Push notifications

---

## Local Development Setup

### Clone the repository

```bash
git clone https://github.com/cam-ortiz/briefly.git
cd briefly
```

### Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Initial Development Focus

The first milestone is intentionally simple:

> Scan RSS feeds, identify new articles, rank them using an LLM, and generate a daily digest.

The initial implementation will prioritize functionality and experimentation over UI polish.

---

## Motivation

Modern technical professionals consume information from dozens of sources every day, making it difficult to identify the small percentage of content that is actually actionable or important.

Briefly aims to reduce that cognitive load by using AI to filter, prioritize, and summarize information automatically.

---

## License

This project is currently unlicensed during early development.

---

## Author

Cameron Ortiz

GitHub: https://github.com/cam-ortiz
