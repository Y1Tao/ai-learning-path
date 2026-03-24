---
name: github-project-learner
description: >
  Analyze GitHub repositories to generate comprehensive learning guides, project overviews, and contribution instructions.
  Use when asked to 'learn a repo', 'explain a project', or 'create a guide' for a GitHub URL.
  This skill automates repo analysis, file structure exploration, and documentation generation.
---

# GitHub Project Learner

This skill helps you rapidly understand and document GitHub repositories.

## Workflow

1.  **Clone Repository**:
    Use `scripts/analyze_repo.py` to clone and analyze the target repository.
    Example: `python scripts/analyze_repo.py --url https://github.com/user/repo`

2.  **Analyze Structure**:
    Review the output from `analyze_repo.py`. This script automatically:
    -   Clones the repo to a temporary directory.
    -   Generates a file tree.
    -   Extracts key metadata from `README.md`, `package.json`, etc.
    -   Identifies core technologies and dependencies.

3.  **Generate Learning Guide**:
    Use the template in `assets/learning-guide-template.md` to create a structured document.
    Fill in the sections based on the analysis results.

## Key Files

-   `scripts/analyze_repo.py`: Main script for cloning and analyzing repositories.
-   `assets/learning-guide-template.md`: Template for the final output document.

## Tips for Analysis

-   **Check Contribution Guidelines**: Look for `CONTRIBUTING.md` or similar files.
-   **Identify Entry Points**: Find `main.py`, `index.js`, `App.java`, etc.
-   **Look for Tests**: Check `tests/` or `spec/` directories to understand usage examples.
-   **Review Configuration**: Check `.env.example`, `docker-compose.yml`, etc., for setup requirements.
