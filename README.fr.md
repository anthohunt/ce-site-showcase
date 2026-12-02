[English](README.md) · **Français**

# ingevision.cloud

[![checks](https://github.com/anthohunt/ce-site-showcase/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/anthohunt/ce-site-showcase/actions/workflows/checks.yml)

**Mon site, construit et entretenu par des agents IA.** Chaque changement passe par une maquette que je valide, et une équipe d'agents vérifie le site en ligne chaque semaine.

> **Dépôt vitrine.** Le code du site est privé. Ce dépôt contient la description, le schéma d'architecture et des enregistrements d'écran du vrai site. Site en ligne : [ingevision.cloud/portfolio](https://ingevision.cloud/portfolio/).

![L'accueil, le portfolio, le dépôt d'un projet, la page des agents et les Services, sur le site en anglais](docs/demo.webp)

*Accueil, Portfolio, le dépôt d'un projet, la page des agents, puis les Services, sur le site en anglais.*

<details><summary>Site en français</summary>

![L'accueil, le portfolio, le dépôt d'un projet, la page de l'équipe de nuit et l'animation d'ouverture, sur le site en français](docs/demo.fr.webp)

*Accueil, Portfolio, le dépôt d'un projet, l'équipe de nuit, puis l'ouverture vue en arrivant d'un autre site.*

</details>

## Pourquoi

Le site présente mon travail d'ingénieur IA, et c'est aussi l'un des projets : des agents Claude Code l'écrivent et l'entretiennent, et je ne fais qu'accepter ou refuser ce qu'ils proposent.

## Ce qu'on trouve sur le site

- **Accueil.** Un logo en forme d'œil suit la souris ; le zoom d'ouverture ne joue que pour un visiteur venu d'un autre site. Trois métiers : développement, formation, consulting.
- **Portfolio.** Quatre projets phares, puis tous les projets rangés par thème. Un projet ouvre sa propre fiche, avec le lien vers son dépôt GitHub.
- **Agents / IA.** Mes agents Claude Code et un agent local, chacun avec son portrait animé et une scène de son travail, et le compteur d'usage réel de mes skills publics.
- **Services.** Cinq domaines reliés aux projets du portfolio, et quatre étapes qui se déplient.
- **Français et anglais.** Chaque page a sa propre adresse dans chaque langue.

## Architecture

![Architecture de ingevision.cloud : des scripts Python fabriquent le site depuis sa source ; une nouveauté part dans une maquette protégée par mot de passe que je relis, puis en ligne après mon accord ; les visiteurs arrivent sur nginx dans le VPS, ouvrent la fiche d'un projet puis son dépôt sur GitHub ; quatre agents sur un poste de test rejouent le site, corrigent ce qui est factuel et posent leurs questions pour le matin](docs/architecture.svg)

<details><summary>Schéma en français</summary>

![Le même schéma d'architecture, avec les libellés en français](docs/architecture.fr.svg)

</details>

## Exploitation

- **En ligne** depuis le 4 novembre 2026.
- **Hébergement.** Mon VPS : nginx dans Docker derrière Traefik, HTTPS avec HSTS, compression Brotli, et une politique de sécurité des contenus sans `unsafe-inline` pour les scripts (les rares scripts en ligne sont autorisés par empreinte).
- **Équipe de nuit.** Quatre agents (qualité, sécurité, performance et accessibilité) repassent sur le site en ligne l'un après l'autre chaque semaine, sur ordinateur et sur téléphone. Chacun corrige ce qui est factuel, vérifie la correction en ligne et pose le reste en questions dans le mail de 6 h.
- **Technologies.** HTML, CSS, JavaScript, GSAP, Python, Claude Code, Playwright.

## Limites

- Le code est privé : rien dans ce dépôt ne peut être construit ni lancé.
- Aucun résultat mesuré (scores Lighthouse, poids des pages dans le temps, corrections faites par les agents) n'est encore publié.

## Ce dépôt

`tests/test_repo.py` vérifie que chaque lien et chaque image des README existe, que les deux langues ont la même structure, que les schémas et les enregistrements sont valides et légers, qu'aucune donnée privée n'est publiée et que les liens externes répondent. Il tourne à chaque push ([workflow checks](.github/workflows/checks.yml)) :

```sh
python -m unittest discover -s tests -v
```

## Licence

© 2026 Anthony Hunt. Tous droits réservés : les textes, schémas et enregistrements peuvent être cités par lien, mais pas réutilisés sans accord.

---

**Anthony Hunt** · [ingevision.cloud](https://ingevision.cloud/portfolio/) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)
