# TOOlS- HAND-ON NOTES

## Scraper

### Languages & Runtime

Node.js (JavaScript/CommonJS) — primary runtime (.nvmrc present)

### Core Libraries & Frameworks

| Category | Tools |
| --- | --- |
| Web Scraping | Playwright, playwright-extra, ScrapingBee, Cheerio, Puppeteer stealth plugins |
| HTTP | Axios, axios-retry |
| Database | Mongoose (MongoDB) |
| AI / LLM | OpenAI SDK, LangChain (@langchain/core, @langchain/openai) |
| Data | csv-parser, json2csv, promised-csv |
| Language Detection | cld, tinyld |
| Validation | Zod |
| CLI | Commander |
| Crypto | md5 |

### Cloud & Infrastructure

| Category | Tools |
| --- | --- |
| Object Storage | AWS S3 (@aws-sdk/client-s3) |
| Serverless | AWS Lambda |
| Infrastructure as Code | Terraform (in terraform-aws/) |
| CI/CD | GitHub Actions (.github/ dir) |

### External Services

- SendGrid — email delivery
- Stripe — billing/invoices
- Google APIs (googleapis) — likely Sheets/Drive
- Slack — notifications (slackUtils/)
- LinkedIn — data scraping (linkedIn/)

### Dev Tooling

| Tool | Purpose |
| --- | --- |
| Jest + @shelf/jest-mongodb | Testing with in-memory MongoDB |
| ESLint | Linting (with unused-imports plugin) |
| Prettier | Code formatting |
| Handlebars | Templating (reports/emails) |
| dotenv | Environment variable management |

### Key Patterns

- Queue-based scraping pipelines (multiple *Pipeline and queue* directories)
- AI agents for engagement/classification tasks
- Cron jobs on an EC2 server managed via Terraform
- MongoDB as the primary data store

## Agents

### Languages & Runtime

- JavaScript (Node.js) — ES modules (`"type": "module"`), Node v25.1.0

### AI / LLM

| Tool | Purpose |
| --- | --- |
| OpenAI SDK (`openai`) | Direct API calls to OpenAI models |
| LangChain (`langchain`, `@langchain/openai`) | Agent orchestration and chaining LLM calls |

### External Services / APIs

| Tool | Purpose |
| --- | --- |
| Unipile Node SDK (`unipile-node-sdk`) | LinkedIn messaging integration (reading/sending LinkedIn conversations) |
| MongoDB / Mongoose (`mongoose`) | Database for storing conversation and user data |

### CLI

- Commander (`commander`) — building the command-line interface for the engagement agent

### Testing

| Tool | Purpose |
| --- | --- |
| Vitest (`vitest`) | Unit test framework |
| `mongodb-memory-server` | In-memory MongoDB for integration tests without a real database |

### Code Quality

- ESLint (`eslint`, `@eslint/js`, `typescript-eslint`) — linting
- Prettier (`prettier`) — code formatting

### DevOps / CI

- GitHub Actions — CI pipeline that runs on every push: installs deps, checks formatting, runs lint, and runs tests

### Utilities

- `dotenv` — environment variable management (API keys, DB URIs)
- `node-fetch` — HTTP requests

In summary: a Node.js AI agent project that uses LangChain + OpenAI for agent logic, Unipile to interact with LinkedIn, MongoDB for persistence, and Vitest + GitHub Actions for testing and CI.

## AI-Agent

### Languages & Runtimes

Python 3.13 — primary language across all sub-projects

### AI / LLM Stack

| Tool | Purpose |
| --- | --- |
| Anthropic SDK (anthropic) | Claude API integration |
| OpenAI SDK (openai) | GPT model access |
| LangChain (langchain, langchain-core) | LLM orchestration framework |
| LangChain integrations | Anthropic, OpenAI, AWS Bedrock, Google Gemini, DeepSeek, Ollama |
| LangSmith | LLM tracing & observability |
| mem0ai | Agent memory management |

### Browser Automation

| Tool | Purpose |
| --- | --- |
| Playwright | Headless browser control |
| browser-use | AI-driven browser automation |
| browser-use-sdk | Extended SDK for browser agents |
| Xvfb | Virtual display for headless browser in Docker |

### Database & Storage

| Tool | Purpose |
| --- | --- |
| MongoDB (pymongo) | Document store (used in email-signup) |
| PostgreSQL (psycopg2) | Relational DB |
| Qdrant | Vector database (for embeddings) |
| FAISS | Local vector similarity search |
| SQLAlchemy | ORM / DB abstraction |
| AWS S3 / boto3 | Cloud object storage |

### Infrastructure & Dev Tools

| Tool | Purpose |
| --- | --- |
| Docker | Containerization |
| uv | Fast Python package manager (replaces pip/poetry) |
| deptry | Dependency hygiene checker |
| PyInstaller | Packaging Python apps to executables |

### Data & ML

| Tool | Purpose |
| --- | --- |
| pandas | Data manipulation |
| NumPy, SciPy, scikit-learn | ML utilities |
| PyTorch | Deep learning (likely for embeddings) |
| tiktoken | Token counting (OpenAI tokenizer) |

### Networking / HTTP

- httpx, aiohttp, requests — HTTP clients (sync and async)
- BeautifulSoup4 — HTML parsing

### Key Architecture Patterns

- Multi-LLM architecture (Anthropic, OpenAI, Gemini, Ollama all wired up)
- Browser automation with AI (browser-use + Playwright)
- Vector search for agent memory (Qdrant / FAISS)
- Dockerized deployment with virtual display for headless browsers

## APP-API

### APP-API: Languages & Runtime

Node.js (JavaScript/CommonJS) — primary runtime (.nvmrc present)

### APP-API: Core Libraries & Frameworks

| Category | Tools |
| --- | --- |
| Web Scraping | Playwright, playwright-extra, ScrapingBee, Cheerio, Puppeteer stealth plugins |
| HTTP | Axios, axios-retry |
| Database | Mongoose (MongoDB) |
| AI / LLM | OpenAI SDK, LangChain (@langchain/core, @langchain/openai) |
| Data | csv-parser, json2csv, promised-csv |
| Language Detection | cld, tinyld |
| Validation | Zod |
| CLI | Commander |
| Crypto | md5 |

### APP-API: Cloud & Infrastructure

| Category | Tools |
| --- | --- |
| Object Storage | AWS S3 (@aws-sdk/client-s3) |
| Serverless | AWS Lambda |
| Infrastructure as Code | Terraform (in terraform-aws/) |
| CI/CD | GitHub Actions (.github/ dir) |

### APP-API: External Services

- SendGrid — email delivery
- Stripe — billing/invoices
- Google APIs (googleapis) — likely Sheets/Drive
- Slack — notifications (slackUtils/)
- LinkedIn — data scraping (linkedIn/)

### APP-API: Dev Tooling

| Tool | Purpose |
| --- | --- |
| Jest + @shelf/jest-mongodb | Testing with in-memory MongoDB |
| ESLint | Linting (with unused-imports plugin) |
| Prettier | Code formatting |
| Handlebars | Templating (reports/emails) |
| dotenv | Environment variable management |

### APP-API: Key Patterns

- Queue-based scraping pipelines (multiple *Pipeline and queue* directories)
- AI agents for engagement/classification tasks
- Cron jobs on an EC2 server managed via Terraform
- MongoDB as the primary data store

## APP-Frontend

### APP-Frontend: Core Stack

| Category | Tool |
| --- | --- |
| Framework | React 18 |
| Language | JavaScript (JSX), TypeScript (type checking only) |
| Build Tool | Vite 7 |
| Package Manager | Yarn 1.x |
| Runtime | Node.js 22 |

### APP-Frontend: UI & Styling

- MUI (Material UI) v5 — component library
- Emotion (@emotion/react, @emotion/styled) — CSS-in-JS
- D3.js — data visualization

### APP-Frontend: State Management & Data Fetching

- Redux + Redux Thunk — state management
- React Redux — React bindings
- Axios — HTTP client

### APP-Frontend: Forms & Validation

- Formik — form management
- Yup — schema validation

### APP-Frontend: Authentication & Services

- Firebase — auth / backend services
- Stripe (@stripe/react-stripe-js) — payments
- AWS S3 (react-aws-s3) — file storage

### APP-Frontend: Routing & Meta

- React Router DOM v6 — routing
- React Helmet — document head management
- React GA4 — Google Analytics

### APP-Frontend: Testing

- Vitest — test runner
- @testing-library/react — component testing
- jsdom — DOM simulation

### APP-Frontend: Code Quality

- ESLint (with react-app, sonarjs, jsx-a11y, react-hooks plugins) — linting
- Prettier — code formatting

### APP-Frontend: Deployment

- Heroku — backend hosting config
- Netlify — frontend hosting (netlify.toml)

## Browser-Automation

### Browser-Automation: Languages & Runtime

- Node.js — JavaScript runtime (ES Modules, "type": "module")
- JavaScript — sole programming language throughout

### Browser-Automation: Browser Automation

Automa — the core tool. The .automa.json files (in tlAutoma/, igCommentingAutoma/, CNT2025/, etc.) are Automa workflow definitions for automating browser actions on TripAdvisor, Instagram, and voting sites without writing browser-driver code

### Browser-Automation: NPM Dependencies

| Package | Purpose |
| --- | --- |
| axios | HTTP requests |
| dotenv | Environment variable management |
| firebase | Firebase/Firestore client for reading/writing data |
| mongoose | MongoDB ODM for database access |
| csv-parser | Reading CSV files |
| json2csv | Converting JSON data to CSV |

### Browser-Automation: Dev Tools

| Tool | Purpose |
| --- | --- |
| prettier | Code formatting (JS + JSON) |
| git + GitHub | Version control, hosted at github.com/WineConx/browser-automation |

### Browser-Automation: Data Formats

- JSON — Automa workflow configs and seed user data
- CSV — Input/output data for user lists

In short: the stack is lightweight — Node.js scripts orchestrate data (Firebase/MongoDB/CSV), and Automa handles all in-browser automation via its JSON-based workflow format.

## DMC-agent

### DMC-agent: Backend

| Tool | Purpose |
| --- | --- |
| Node.js | Runtime environment |
| Express.js | HTTP server and API routing |
| OpenAI SDK (openai v5) | Calling GPT models for chat and itinerary generation |
| dotenv | Loading environment variables from .env |
| nodemon | Auto-restarting the server during development |
| zlib / fs / path | Built-in Node modules for compression, file I/O, and paths |

### DMC-agent: Frontend

| Tool | Purpose |
| --- | --- |
| Vanilla HTML/CSS/JS | UI (no framework — served statically via Express) |

### DMC-agent: AI / LLM Features

| Feature | Details |
| --- | --- |
| GPT model (via OpenAI API) | Used for both the chat concierge (gpt-*) and itinerary generation (gpt-5.4) |
| web_search_preview tool | OpenAI built-in tool used in itinerary generation to verify real-world info (hotel status, weather, etc.) |
| Structured JSON output | responses.parse with a JSON Schema (TravelItinerary) for typed itinerary output |
| System prompt engineering | Detailed prompts define the concierge persona, conversation flow, and output format |

### DMC-agent: Infrastructure / Workflow

| Tool | Purpose |
| --- | --- |
| Daily usage limits (usage.json) | File-based rate limiting for chat and generation requests |
| Git + GitHub | Version control, hosted at github.com/WineConx/dmc-agent |

In summary: this is a Node.js + Express backend app using the OpenAI API with structured outputs and web search grounding, serving a plain HTML/JS frontend — no frontend framework, no database, no cloud hosting visible in the code.

## Content-generation

### Tools Used

#### 1. AI / Orchestration

- **Claude Code** — the primary AI coding assistant / orchestration layer; runs all subagents and skills
- **Higgsfield AI CLI (`@higgsfield/cli`)** — the generation backend, installed via npm

#### 2. Claude Code Custom Subagents (`.claude/agents/`)

Five purpose-built agents, each with scoped tools:

| Agent | Role |
| --- | --- |
| `cataloguer` | Vision-analyzes brand assets, writes `CATALOG.md` |
| `director` | Reads script + brand context, produces shot plan |
| `cinematographer` | Converts shot plan → structured JSON specs |
| `photographer` | Generates anchor stills (resolves BLOCKED shots) |
| `downloader` | Polls Higgsfield jobs, downloads results |

#### 3. Higgsfield Skills (invokable as slash commands)

- `/higgsfield:generate` — image & video generation (Kling 3.0, Seedance 2.0, Nano Banana 2, etc.)
- `/higgsfield:product-photoshoot` — studio-quality product photography
- `/higgsfield:marketplace-cards` — marketplace listing image sets
- `/higgsfield:soul` — Soul character training for face-consistent talent

#### 4. AI Video/Image Models (via Higgsfield)

| Model | Use |
| --- | --- |
| Kling 3.0 | Video with `--start-image` and `--image` support |
| Seedance 2.0 | Landscape/environment video |
| Nano Banana 2 | Reference still generation (image model) |
| GPT Image 2 | Product photoshoot backend |

#### 5. Shell / Data Tools

- **jq** — extracts prompt fields from shot JSON for generation commands
- **curl** — downloads generated video files
- **zsh** — shell scripting for generation and download loops

#### 6. Video Editing (offline)

- CapCut or Adobe Premiere — final edit, LUT application, text overlays, export

#### 7. Version Control

- Git — source control for the pipeline code and scripts

In short: a Claude Code + Higgsfield CLI stack where Claude handles planning/orchestration and Higgsfield handles AI generation, glued together with jq/curl shell scripts and finished in a traditional NLE.

## Machine-Learning

### Machine-Learning: Languages & Runtime

Python 3 — primary language across all sub-projects, notebooks in Jupyter (.ipynb)

### Machine-Learning: Core ML & NLP Libraries

| Category | Tools |
| --- | --- |
| Topic Modeling | top2vec, gensim, BERTopic |
| NLP / Text Processing | spaCy (en_core_web_sm, en_core_web_lg), NLTK, cleantext, langdetect |
| Embeddings & Transformers | sentence-transformers, transformers (HuggingFace), torch (PyTorch) |
| ML / Classification | scikit-learn |

### Machine-Learning: RAG (Retrieval-Augmented Generation) Stack

| Category | Tools |
| --- | --- |
| LLM API | openai (OpenAI API v1.59) |
| Orchestration | langchain, langchain-community, langchain-experimental |
| Vector Store | faiss-cpu |
| Tokenization | tiktoken |

### Machine-Learning: Data & Clustering

| Category | Tools |
| --- | --- |
| Data Processing | pandas, numpy, openpyxl |
| Clustering | hdbscan, umap-learn |
| Dimensionality Reduction | UMAP |

### Machine-Learning: Utilities & Infrastructure

| Category | Tools |
| --- | --- |
| Geo / Location | geonamescache, iso-639 |
| Similarity | python-Levenshtein |
| Database | SQLAlchemy |
| Web Scraping | selenium |
| Visualization | matplotlib, plotly |
| Environment | python-dotenv, virtualenv |
| Testing | pytest |
| Notebooks | Jupyter (.ipynb) |

### Machine-Learning: Key Architecture Patterns

- Text cleaning & language filtering pipeline (spaCy, NLTK, langdetect)
- Topic modeling progression: Top2Vec → Gensim → BERTopic
- Semantic search with sentence-transformers + FAISS vector store
- RAG system using OpenAI API + LangChain for retrieval-augmented generation
