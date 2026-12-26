# Resume Tailor

An AI-powered resume analysis and career guidance application built with
[CrewAI](https://www.crewai.com/) and [Streamlit](https://streamlit.io/).

Paste a job description and optionally add your resume to receive a structured
analysis that identifies matching skills, skill gaps, career guidance, and
resume improvements aligned with the role.

## Features

- **Job description analysis**: Summarizes the role and the expertise it requires.
- **Resume matching**: Highlights relevant technologies and keywords to include.
- **Skill gap identification**: Shows the most important areas to improve.
- **Experience-aware guidance**: Adapts recommendations for fresher, junior,
  mid-level, senior, lead, and architect profiles.
- **Tailored resume rewrite**: Rewrites resume bullet points for a stronger match
  with the target job.
- **Resume-free mode**: Produces job summary, key technologies, and a career
  roadmap when no resume is supplied.
- **Markdown export**: Downloads the complete analysis from the Streamlit interface.

## How It Works

The application uses a sequential CrewAI crew containing one specialized agent:

1. The Streamlit UI or CLI collects the job description, resume, years of
   experience, and expertise level.
2. The `resume_tailor` agent compares the inputs against the job requirements.
3. The tailored task generates role-specific analysis and resume recommendations.
4. The result is displayed in the browser or written to the `output/` directory.

The agent and task prompts are configured in:

- `src/resume_tailor/config/agents.yaml`
- `src/resume_tailor/config/tasks.yaml`

## Tech Stack

- Python 3.10–3.13
- CrewAI
- Streamlit
- Ollama or another LiteLLM-compatible model provider
- UV for dependency management

## Getting Started

### 1. Prerequisites

- Python 3.10, 3.11, 3.12, or 3.13
- [UV](https://docs.astral.sh/uv/)
- [Ollama](https://ollama.com/) if using the default local model

Install UV if needed:

```bash
pip install uv
```

### 2. Clone and Install

```bash
git clone https://github.com/AswinBala007/resume_tailor_agent.git
cd resume_tailor
uv sync
```

### 3. Configure the Model

Create a `.env` file in the project root if it does not exist:

```dotenv
MODEL=ollama/gemma4:latest
```

Pull the default model and start Ollama:

```bash
ollama pull gemma4:latest
ollama serve
```

To use another provider supported by CrewAI, set `MODEL` to the appropriate
LiteLLM model identifier and add the provider's required credentials to `.env`.
Keep credentials out of Git; `.env` is excluded by `.gitignore`.

## Run the Streamlit App

```bash
uv run streamlit run ui/streamlit_app.py
```

Open the local URL shown by Streamlit, then enter:

- Job description
- Resume, or leave it blank
- Years of experience
- Expertise level

Select **Analyze** to generate the results. The app provides a
**Download Results** button for saving the response as Markdown.

## Run the Crew from the CLI

Update the placeholder inputs in `src/resume_tailor/main.py`, then run:

```bash
uv run crewai run
```

The CLI crew writes the generated Markdown document to `output/` using a
timestamped filename.

## Example Output

With a resume, the generated report includes:

1. **JD Summary**
2. **Matching Skills**
3. **Skill Gaps**
4. **Career Guidance**
5. **Tailored Resume**

Without a resume, the report includes:

1. **JD Summary**
2. **Key Technologies**
3. **Career Path**

## Project Structure

```text
resume_tailor/
├── src/resume_tailor/
│   ├── crew.py                 # CrewAI agent, task, and process definitions
│   ├── main.py                 # CLI entry point and placeholder inputs
│   ├── config/
│   │   ├── agents.yaml         # Agent role, goal, and backstory
│   │   └── tasks.yaml          # Prompt and expected output
│   └── tools/
│       └── custom_tool.py      # Example custom tool scaffold
├── ui/
│   └── streamlit_app.py        # Streamlit interface
├── knowledge/
├── output/                     # CLI-generated Markdown reports
├── tests/
├── pyproject.toml
└── uv.lock
```

## Customization

- Update the agent in `src/resume_tailor/config/agents.yaml`.
- Adjust the analysis structure and resume instructions in
  `src/resume_tailor/config/tasks.yaml`.
- Change the crew process or output filename in
  `src/resume_tailor/crew.py`.
- Replace or extend the placeholder CLI inputs in
  `src/resume_tailor/main.py`.
- Add project-specific CrewAI tools under
  `src/resume_tailor/tools/`.

## Privacy

Resume and job description data is sent to the configured language model provider.
Using a local Ollama model keeps processing on your machine. When a hosted model
provider is selected, review that provider's data and retention policies before
processing sensitive information.

## License

Add an appropriate license for the repository before publishing it. Until a
license is added, all rights remain with the project author.
