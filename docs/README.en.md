# MusicEdu AI — MusicEdu Planner v0.1.0

[Português](../README.md) · [MIT License](../LICENSE)

An open-source music education toolkit for early childhood and elementary teachers. The first version generates bilingual, rule-based lesson plans with no external AI API or paid service. Generative AI is not implemented yet.

## Features
- Three early childhood age bands and grades 1–5.
- Six topics: rhythm, group singing, sound perception, recorder (elementary only), instruments and notation.
- 10–90 minute lessons with goals, resources, timed activities, formative assessment and optional accessibility supports.
- Suggested Brazilian BNCC curriculum references; Portuguese and English UI and plans; Markdown and text export.

## Run locally
Use Python 3.11 or 3.12. Clone the repository, create a virtual environment, then:
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
python -m unittest discover -s tests -v
```

Open the local address printed by Streamlit. For environment activation and cloning see the [Portuguese guide](../README.md).

## Responsible use and impact
Teachers must review all plans, curricular references, activity length and accessibility. BNCC is Brazil's national curriculum; codes are suggested rather than officially certified mappings. Do not publish identifiable student information or diagnoses. The application has no account, database or AI API. Adoption and time savings are not yet measured. Future evaluation should rely on voluntary, non-identifiable feedback.

See the [roadmap](ROADMAP.md) and [contribution guide](../CONTRIBUTING.md).
