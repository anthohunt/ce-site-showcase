**English** · [Français](README.fr.md)

# ingevision.cloud

[![checks](https://github.com/anthohunt/ce-site-showcase/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/anthohunt/ce-site-showcase/actions/workflows/checks.yml)

**My website, built and maintained by AI agents.** Every change goes through a mockup I approve, and a team of agents checks the live site every week.

> **Showcase repository.** The site's code is private. This repository holds the description, the architecture diagram and screen recordings of the real site. Live site: [ingevision.cloud/en](https://ingevision.cloud/en/).

![The home page, the portfolio, a project's repository, the agents page and Services, on the English site](docs/demo.webp)

*Home, Portfolio, a project's repository, the agents page, then Services, on the English site.*

<details><summary>French site</summary>

![The French home page, the portfolio, a project's repository, the night team page and the opening animation](docs/demo.fr.webp)

*Home, Portfolio, a project's repository, the night team, then the opening animation seen when arriving from another site.*

</details>

## Why

The site presents my work as an AI engineer, and it is also one of the projects: Claude Code agents write and maintain it, and I only approve or refuse what they propose.

## What is on the site

- **Home.** An eye-shaped logo follows the mouse; the opening zoom plays only for visitors coming from another site. Three activities: development, training, consulting.
- **Portfolio.** Four flagship projects, then every project grouped by theme. A project opens its own page, with a link to its GitHub repository.
- **Agents / AI.** My Claude Code agents and one local agent, each with an animated portrait and a scene of its work, plus a live count of how my public skills are used.
- **Services.** Five areas linked to portfolio projects, and four steps that unfold.
- **French and English.** Every page has its own address in each language.

## Architecture

![ingevision.cloud architecture: Python scripts build the site from its source; a new feature goes to a password-protected mockup that I review, then goes live after I approve it; visitors reach nginx on the VPS, open a project page, then its repository on GitHub; four agents on a test machine replay the site, fix what is factual and send their questions for the morning](docs/architecture.svg)

<details><summary>French diagram</summary>

![The same architecture diagram with French labels](docs/architecture.fr.svg)

</details>

## Deployment

- **Live** since 4 November 2026.
- **Hosting.** My VPS: nginx in Docker behind Traefik, HTTPS with HSTS, Brotli compression, and a content security policy without `unsafe-inline` for scripts (the few inline scripts are allowed by hash).
- **Night team.** Four agents (quality, security, performance and accessibility) go over the live site one after the other every week, on desktop and phone. Each fixes what is factual, checks the fix online, and leaves the rest as questions in the 6 a.m. email.
- **Stack.** HTML, CSS, JavaScript, GSAP, Python, Claude Code, Playwright.

## Limits

- The code is private, so nothing in this repository can be built or run.
- No measured results (Lighthouse scores, page weight over time, fixes made by the agents) are published yet.

## This repository

`tests/test_repo.py` checks that every README link and image resolves, that both languages have the same structure, that the diagrams and recordings are valid and light, that no private data is published, and that the external links answer. It runs on every push ([checks workflow](.github/workflows/checks.yml)):

```sh
python -m unittest discover -s tests -v
```

## Licence

© 2026 Anthony Hunt. All rights reserved: the texts, diagrams and recordings may be linked to but not reused without permission.

---

**Anthony Hunt** · [ingevision.cloud](https://ingevision.cloud/en/) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)
