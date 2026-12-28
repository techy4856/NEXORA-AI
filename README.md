# 🧠 NEXORA AI
### Intelligence Beyond Answers

**NEXORA AI** is an experimental, locally powered AI decision-support chatbot designed to help users analyze choices, identify potential risks, and discover contradictions between current decisions and previous commitments.

Unlike a traditional chatbot focused only on answering questions, NEXORA aims to help users examine the reasoning behind their decisions.

NEXORA is currently an early-stage prototype.

---

## 🚀 Project Vision

Our vision is to develop an intelligent decision-support system that can:

- Understand user goals.
- Remember important decisions.
- Analyze the reasoning behind choices.
- Identify potential contradictions.
- Detect risks and unsupported assumptions.
- Compare new decisions against previous commitments.
- Recommend practical alternatives.
- Help users make more informed decisions.

The long-term goal is to evolve NEXORA into a reliable decision-intelligence platform.

---

## ✨ Features

### 🤖 1. AI Chatbot

NEXORA provides a conversational AI interface powered by a locally running language model.

Features include:

- Natural-language conversations
- Context-aware responses
- Conversation history
- Goal-oriented assistance
- AI-generated recommendations

### 🧬 2. Decision DNA Engine

Decision DNA is NEXORA's flagship concept.

Users can enter:

1. Their goal
2. Their proposed decision
3. The reasoning behind that decision

NEXORA analyzes the information and produces:

- Decision summary
- Potential contradictions
- Risk analysis
- Alternative approaches
- Recommendations

Decision analysis is AI-generated and should not be treated as guaranteed or professional advice.

### 🧠 3. Persistent Memory

NEXORA uses SQLite to store:

- Chat messages
- User goals
- Previous decisions
- Decision reasoning

This allows the application to reference earlier information during future interactions.

The current prototype uses a shared local database and does not support separate user accounts.

### 🔍 4. Decision DNA Memory Scanner

The Memory Scanner compares a proposed decision with previously saved decisions.

It attempts to identify:

- Related previous decisions
- Potential conflicts
- Inconsistent commitments
- Missing information
- Possible risks
- Practical recommendations

The scanner references previous decision records when generating its analysis.

Contradiction detection is AI-assisted and may produce incorrect conclusions.

### 💻 5. Local AI Processing

NEXORA uses Ollama to run language models locally.

Benefits include:

- No OpenAI API credits required
- Local AI inference
- Support for compatible NVIDIA GPUs
- No per-message cloud API charges
- Greater control over the local development environment

An internet connection is required for initial software and model downloads.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend programming |
| Flask | Web application framework |
| Ollama | Local AI inference |
| Llama 3.2 3B | Default language model |
| SQLite | Persistent local database |
| HTML | Website structure |
| CSS | Interface styling |
| JavaScript | Frontend interactions |
| Git | Version control |
| GitHub | Source-code hosting |

---

## 📁 Project Structure

    NEXORA_AI/
    |
    |-- app.py
    |-- brain.py
    |-- database.py
    |-- decision_scanner.py
    |-- requirements.txt
    |-- README.md
    |-- .env
    |-- .gitignore
    |
    |-- templates/
    |   |-- index.html
    |
    |-- static/
        |-- style.css
        |-- script.js

Note: The `.env` file is not uploaded to GitHub.

The SQLite database is created locally when the application starts.

---

## ⚙️ Installation Guide

### Step 1: Install Python

Install a compatible version of Python.

Verify installation:

    py --version

### Step 2: Install Ollama

Download Ollama from:

https://ollama.com/download

Install the Windows version.

Verify installation:

    ollama --version

### Step 3: Download the AI Model

Run:

    ollama pull llama3.2:3b

Test the model:

    ollama run llama3.2:3b

Type `/bye` to exit the model's interactive chat.

### Step 4: Download NEXORA

Clone the GitHub repository:

    git clone YOUR_REPOSITORY_URL

Replace `YOUR_REPOSITORY_URL` with the actual repository URL.

Open the downloaded project folder.

### Step 5: Install Python Dependencies

Run:

    py -m pip install -r requirements.txt

Required dependencies:

- Flask
- Ollama Python library
- python-dotenv

### Step 6: Configure the Environment

Create a file named:

    .env

Inside the main project folder.

Add:

    OLLAMA_MODEL=llama3.2:3b

Save the file.

No OpenAI API key is required for the Ollama version.

### Step 7: Start NEXORA

Run:

    py app.py

### Step 8: Open the Website

Open your browser and visit:

http://127.0.0.1:5000

NEXORA should now be accessible locally.

---

## 🧪 Example: Decision DNA

### User Goal

Save ₹20,000 to start a business.

### Proposed Decision

Spend ₹25,000 on gaming equipment.

### Reasoning

Improve gaming performance.

### Possible NEXORA Analysis

**Potential contradiction:**

The proposed expense may conflict with the stated savings goal.

**Risk:**

Spending the money could delay reaching the business savings target.

**Alternative:**

Delay the purchase, reduce the budget, or establish a separate savings plan.

**Recommendation:**

Review available funds and prioritize financial commitments before making the purchase.

This example is illustrative. Actual model responses may vary.

---

## 🧬 Decision DNA Memory Scanner

The Memory Scanner extends the basic Decision DNA engine.

### Example

Previous decision:

"I will avoid unnecessary expenses while saving for my business."

New decision:

"I want to purchase expensive gaming equipment."

NEXORA examines the new decision alongside previously saved records.

It then attempts to identify possible inconsistencies.

The scanner does not automatically prove that a contradiction exists.

---

## 🖥️ Hardware

NEXORA can use compatible hardware for local AI inference.

The project has been developed and tested on:

- Laptop: Lenovo LOQ 15AHP10
- Processor: AMD Ryzen 7 250
- GPU: NVIDIA GeForce RTX 5050
- RAM: 16GB DDR5 5600MHz
- Storage: 1TB SSD
- Operating System: Windows
- Python: 3.14.6

During local testing with Llama 3.2 3B, GPU utilization reached approximately 100%, with around 3.5GB VRAM usage and a reported maximum GPU temperature of 58°C.

These observations describe one development environment and are not universal performance benchmarks.

---

## 🔐 Privacy and Security

NEXORA currently runs as a local development application.

Security considerations:

- Never commit `.env` files containing secrets.
- Never publish API keys or credentials.
- Keep local databases private.
- Avoid entering sensitive business information into an unsecured deployment.
- Do not expose the Flask development server publicly.
- Add authentication before implementing multi-user access.
- Validate AI-generated recommendations independently.

The current prototype is not production-ready.

---

## ⚠️ Known Limitations

- AI responses may contain factual errors.
- Risk assessments are qualitative.
- Decision analysis is not independently verified.
- The current application has no user authentication.
- Stored data is not separated by user.
- The Memory Scanner examines a limited number of previous records.
- The application does not automatically monitor external business systems.
- Future predictions are not implemented.
- The project has not undergone a professional security audit.

---

## 🗺️ Development Roadmap

### Version 1.0: Foundation

- [x] Flask backend
- [x] AI chat interface
- [x] SQLite database
- [x] Decision DNA analysis
- [x] Local Ollama integration

### Version 1.1: Memory Scanner

- [x] Decision history retrieval
- [x] Memory-based comparison
- [x] Potential contradiction analysis
- [x] Risk-level suggestions

### Version 2.0: Advanced Decision DNA

- [ ] Structured decision relationships
- [ ] Automatic contradiction detection
- [ ] Evidence tracking
- [ ] Decision dependency mapping
- [ ] Improved memory retrieval
- [ ] Confidence and uncertainty indicators

### Version 3.0: Decision Intelligence

- [ ] Scenario simulation
- [ ] Decision impact analysis
- [ ] Project-based memory
- [ ] Interactive decision visualization
- [ ] Exportable analysis reports

### Version 4.0: Enterprise Research

- [ ] User authentication
- [ ] Separate user workspaces
- [ ] Role-based permissions
- [ ] Secure integrations
- [ ] Audit logs
- [ ] Enterprise security review

These features are planned concepts, not currently available functionality.

---

## 🎯 Long-Term Goals

NEXORA aims to evolve beyond conventional conversational assistance.

The long-term research direction includes:

1. Decision relationship mapping
2. Contextual contradiction detection
3. Evidence-based risk analysis
4. Goal consistency monitoring
5. Scenario comparison
6. Explainable recommendations

The objective is to create a practical system that helps users understand how their decisions relate to their long-term goals.

---

## 🤝 Contributions

NEXORA is an early-stage experimental project.

Suggestions, bug reports, and constructive feedback are welcome when the repository is made available for collaboration.

---

## 👨‍💻 Developer

**Vatsal Tiwari**

Independent AI development project.

Built using Python, Flask, Ollama, SQLite, HTML, CSS, and JavaScript.

AI-assisted tools were used during development.

---

## 📌 Project Status

**Status:** Early-stage prototype

**Current version:** 1.1

**Primary focus:** Decision DNA and memory-based decision analysis

NEXORA is under active experimentation and development.

---

## ⭐ Support NEXORA

If you find the project interesting, consider starring the repository on GitHub.

Feedback and testing can help improve the project.

---

### NEXORA AI
**Intelligence Beyond Answers**

*Building toward more thoughtful, explainable decision intelligence.*
