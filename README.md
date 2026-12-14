# Equally

### Different identities. Equal dignity.

Equally is an AI-powered educational platform that promotes gender equality, challenges harmful stereotypes, and encourages respectful conversations about gender, identity, rights, and inclusion.

Developed for DS314 — Introduction to Generative AI, the project aligns with United Nations Sustainable Development Goal 5: Gender Equality.

## Project Developers

- Aira Grettel Dahe
- Jave Melchor Odchigue

## Project Overview

Gender-based stereotypes, misinformation, and discrimination continue to influence everyday experiences, opportunities, and social relationships.

Equally provides an accessible learning environment where users can ask questions, examine assumptions, explore different perspectives, and understand gender-related rights.

The platform recognizes the importance of women's empowerment while also addressing harmful gender expectations affecting men and LGBTQIA+ individuals.

Its guiding principle is that equality does not require one gender to be superior to another.

## Sustainable Development Goal

SDG 5 — Gender Equality

The project supports awareness of gender equality and the empowerment of women and girls through education, reflection, and evidence-based information.

Official reference:
https://sdgs.un.org/goals/goal5

## Project Objectives

- Promote awareness of gender equality and inclusivity.
- Address misconceptions about feminism.
- Recognize misogyny, misandry, and harmful gender stereotypes.
- Encourage respectful discussion of LGBTQIA+ identities and SOGIESC.
- Provide educational information about Philippine gender-related laws.
- Encourage critical thinking through interactive learning.
- Demonstrate the practical application of generative AI, tool calling, conversation memory, and retrieval-augmented generation.

## Features

### 1. Open Conversations

An AI-powered conversation interface where users can ask questions about gender equality, feminism, discrimination, identity, and inclusion.

### 2. Challenge the Bias

A rule-based educational assessment that identifies predefined patterns of potential gender bias.

The assessment provides:

- Potential bias categories
- Matched language patterns
- Educational explanations
- Inclusive alternatives
- Supporting references
- Context and interpretation limitations

The assessment evaluates statements rather than a person's character or intentions.

### 3. Different Perspectives

An interactive activity containing eight original fictional scenarios involving gender stereotypes, masculinity, leadership, employment, harassment, and inclusion.

Users select a response and receive educational feedback, a recommended response, and a reflection question.

### 4. Myth vs. Fact

An interactive learning activity containing twelve statements about gender equality, feminism, gender roles, SOGIESC, and legal awareness.

Users identify whether a statement is a myth or a fact and receive an explanation based on the educational dataset.

### 5. Know Your Rights

An expandable legal awareness section covering:

- Republic Act No. 9710 — Magna Carta of Women
- Republic Act No. 11313 — Safe Spaces Act
- Republic Act No. 9262 — Anti-Violence Against Women and Their Children Act
- Republic Act No. 7877 — Anti-Sexual Harassment Act
- SOGIESC Equality Bill — Legislative proposal record

The platform distinguishes enacted legislation from legislative proposals and provides links to relevant reference materials.

### 6. Identity and Inclusion

Educational conversations about sexual orientation, gender identity, gender expression, sex characteristics, and respectful communication.

## Technology Stack

### Frontend

- HTML5
- CSS3
- Vanilla JavaScript
- SVG illustrations and icons

### Backend

- Python
- FastAPI
- Uvicorn
- Pydantic

### Artificial Intelligence

- Google Gemini API
- LangChain Google Generative AI
- LangGraph
- System prompting
- Conversation memory
- AI tool calling
- Retrieval-Augmented Generation

### Development Tools

- Visual Studio Code
- Git
- GitHub
- GitHub Desktop

## System Architecture

Equally follows the modular architecture provided by the course starter template.

The conversational system processes user messages through the agent workflow. The AI model can request registered tools when additional information or educational functionality is required.

The knowledge retrieval tool searches the local dataset and returns relevant passages with supporting references.

Dedicated interactive activities communicate directly with FastAPI endpoints and reuse the same Python functions. This allows activity evaluation without relying on the AI model to remember the selected question.

### Conversational Workflow

User Input
    |
    v
Web Interface
    |
    v
FastAPI Backend
    |
    v
Agent Controller and Conversation Memory
    |
    v
LangGraph Workflow and Gemini Model
    |
    v
Registered Tools, when needed
    |
    v
Educational Response

### Interactive Activity Workflow

User Selection
    |
    v
JavaScript Interface
    |
    v
FastAPI Activity Endpoint
    |
    v
Python Educational Tool
    |
    v
Structured Result and Feedback

## Registered AI Tools

| Tool | Description |
| --- | --- |
| search_knowledge | Retrieves relevant passages and supporting references from the knowledge base. |
| check_gender_bias | Screens statements for predefined gender bias patterns. |
| get_scenario | Retrieves an interactive educational scenario. |
| evaluate_response | Evaluates a selected scenario response. |
| get_myth_fact | Retrieves Myth vs. Fact statements and evaluates submitted answers. |

## Retrieval-Augmented Generation

Equally implements a lightweight, keyword-based retrieval system using a curated JSON knowledge base.

The retrieval process includes:

1. Loading educational documents.
2. Normalizing the search query.
3. Removing common stop words.
4. Comparing relevant words and phrases.
5. Calculating document relevance scores.
6. Selecting up to three relevant entries within the output limit.
7. Returning educational content and supporting references.

The AI model uses retrieved information to support its responses.

This implementation uses lexical retrieval rather than embedding-based semantic search.

## Knowledge Base

The project contains twenty curated educational knowledge entries across five categories.

| Category | Entries |
| --- | ---: |
| Gender Equality | 3 |
| Gender Bias | 5 |
| Identity and Inclusion | 5 |
| Philippine Laws | 5 |
| Sustainable Development | 2 |
| Total | 20 |

Additional educational materials include:

- 8 fictional perspective-taking scenarios
- 12 Myth vs. Fact statements
- 7 predefined gender bias rule categories

The fictional scenarios are original learning exercises and are not presented as actual reported incidents.

## Knowledge Sources

The educational dataset draws from references including:

- United Nations
- UNESCO
- World Health Organization
- UNAIDS
- National Library of Medicine
- American Psychological Association
- Philippine legislative and legal resources
- LawPhil

Individual source names and URLs are stored within the knowledge base.

Legal summaries are educational resources and do not represent live legislative updates.

## System Prompt and Guardrails

The system prompt defines the AI companion's identity, educational objectives, communication style, and behavioral boundaries.

Equally is instructed to:

- Promote equal dignity and respectful treatment.
- Avoid gender-based hostility and discriminatory generalizations.
- Recognize different experiences of gender inequality.
- Respect personal identities and privacy.
- Distinguish factual information from opinions.
- Avoid fabricated statistics and references.
- Distinguish enacted laws from proposed legislation.
- Avoid presenting educational information as professional legal advice.
- Provide respectful feedback during interactive activities.
- Acknowledge uncertainty and knowledge limitations.

These instructions reduce undesirable behavior but cannot guarantee that every generated response will be accurate or appropriate.

## API Endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | / | Main website |
| GET | /api/session | Retrieve conversation session information |
| POST | /api/chat | Process an AI conversation message |
| POST | /api/reset | Start a new conversation |
| POST | /api/activities/bias | Perform gender bias screening |
| POST | /api/activities/scenario | Retrieve a scenario |
| POST | /api/activities/scenario/answer | Evaluate a scenario response |
| POST | /api/activities/myth-fact | Retrieve or evaluate a Myth vs. Fact statement |

## Project Structure

    Equally/
    |
    |-- agent/
    |   |-- __init__.py
    |   |-- controller.py
    |   |-- memory.py
    |   |-- prompt.py
    |   |-- workflow.py
    |
    |-- knowledge/
    |   |-- equality.json
    |
    |-- tools/
    |   |-- __init__.py
    |   |-- activities_api.py
    |   |-- bias.py
    |   |-- myth_fact.py
    |   |-- registry.py
    |   |-- retrieval.py
    |   |-- scenarios.py
    |
    |-- web/
    |   |-- activities.js
    |   |-- chat.js
    |   |-- index.html
    |   |-- rights.js
    |   |-- rights.json
    |   |-- style.css
    |
    |-- .gitignore
    |-- main.py
    |-- README.md
    |-- requirements.txt

## Installation and Local Setup

### 1. Clone the Repository

    git clone https://github.com/Airaietty/Equally.git
    cd Equally

Alternatively, clone the repository using GitHub Desktop.

### 2. Create a Virtual Environment

For Windows:

    py -m venv .venv

### 3. Install Dependencies

    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

### 4. Configure Environment Variables

Create a .env file in the root directory.

    GEMINI_API_KEY=your_api_key_here
    GEMINI_MODEL=gemini-3.1-flash-lite

Use a valid Gemini API key and a supported model available to your account.

Do not commit or publicly share the .env file.

### 5. Run the Application

    .\.venv\Scripts\python.exe main.py

Open the following address in a browser:

    http://127.0.0.1:8000/

API documentation is available locally at:

    http://127.0.0.1:8000/docs

## Updating Legal Resources

The Know Your Rights section uses a public JSON copy of the legal entries.

After updating the legal entries in knowledge/equality.json, regenerate web/rights.json to maintain consistency between the knowledge base and the website.

## Project Limitations

- The knowledge base contains a limited collection of educational documents.
- Keyword-based retrieval may miss unfamiliar wording or retrieve loosely related information.
- AI-generated responses may contain inaccuracies.
- The bias assessment primarily recognizes predefined English language patterns.
- A detected language pattern does not establish a person's intentions.
- The interactive scenarios simplify complex social situations for educational purposes.
- Activity progress resets when the webpage is refreshed.
- The chatbot depends on Gemini API availability and usage limits.
- Legal and legislative information is not automatically updated in real time.
- The platform is not a replacement for professional legal or mental health services.

## Privacy and Security

API credentials are stored locally through environment variables and excluded from the repository.

Users are discouraged from submitting sensitive personal information.

AI conversations may be processed through the configured external AI service.

The application is intended as an academic prototype and is not designed to provide confidential counseling or case management.

## Project Contributions

### Aira Grettel Dahe

- Project conceptualization and system development
- User interface and experience design
- Frontend and backend implementation
- AI system prompting and guardrails
- Knowledge base development
- Retrieval implementation
- Educational tool development
- Interactive activity integration
- Initial functionality testing

### Jave Melchor Odchigue

Planned contributions include:

- System review and quality assurance
- Functional and usability testing
- Content verification
- Identification of bugs and inconsistencies
- Suggestions for system improvements
- Project documentation and presentation preparation

Final contributions will be updated based on completed work.

## Project Status

Core application features have been implemented.

The project is undergoing final verification, documentation, and deployment preparation.

## Academic Purpose

Developed as an academic project for DS314 — Introduction to Generative AI.

Equally demonstrates how generative AI can support education, critical thinking, and awareness of social issues through responsible system design.

---

### Equally

Different identities. Equal dignity.

Equality begins with understanding.

2026 Academic Project
