# Contributing to ai-collections

Thanks for helping. This repo is a reference, so accuracy matters more than volume.

## Ways to contribute

- **Report a problem**: a broken link, wrong release date, wrong VRAM figure, or code that fails. Use the "Bug or incorrect information" issue template.
- **Suggest a model or framework**: use the "New model or framework" template.
- **Report a problem with a recreated pipeline**: use the "Recreation pipeline issue" template.
- **Open a pull request** that adds or fixes a page.

## Adding or editing a page

[AGENTS.md](AGENTS.md) is the full rulebook (it is written for both people and AI agents). In short:

1. Put the page in the right folder: `models/<category>/<subcategory>/<slug>.md` or `frameworks/<domain>/<subcategory>/<slug>.md`.
2. Follow the page template in AGENTS.md, in the same section order.
3. Take facts from primary sources only: the Hugging Face model API, the arXiv API and BibTeX, and the official GitHub repo. Never guess a date or a parameter count.
4. Label every hardware or speed figure that is an estimate, and use the formulas in AGENTS.md.
5. Code examples must run as written: download with `hf download`, no API keys or tokens in code.
6. No emojis and no references to personal or private projects.
7. Add a row to the right table in `README.md` and update the count badges.

## Recreated pipelines (`recreations/`)

- Reuse official code wherever it exists; recreate only the missing parts.
- Each README starts with a table of what is official and what is recreated. Never present recreated results or weights as official.
- Include a `test_smoke.py` that runs offline without a GPU.
- Do not commit weights or checkpoints. Link uploaded weights instead, labelled "recreated, unofficial".

## Before you open a pull request

- [ ] Every link resolves (Hugging Face may return HTTP 429 in bulk checks; retry slowly before calling a link broken).
- [ ] Every Python code block parses (`python -c "import ast; ast.parse(open('file.py').read())"`).
- [ ] `README.md` index and badges are updated.
- [ ] Estimates are labelled and licenses of upstream models or code are stated.

## License

By contributing, you agree that your contributions are licensed under the [MIT License](LICENSE). Third-party models, weights and code keep their own licenses.
