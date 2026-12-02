# Revue du 02/12/2026 : ce-site-showcase, terminée

- Branche : https://github.com/anthohunt/ce-site-showcase/tree/revue-0212 (rien n'est fusionné dans main)
- CI verte sur le dernier commit du code (dacecf8) : https://github.com/anthohunt/ce-site-showcase/actions/runs/46906994028
- Audit complet : [docs/audit-0212.md](audit-0212.md) (33 critiques, fait par un agent neuf, en lecture seule)
- Site vérifié le 02/12 vers 14 h 40 UTC (https://ingevision.cloud/en/ai-agents/, /en/portfolio/, /portfolio/, en-têtes HTTP)

## Commits de la revue

1. `2c84b11` Tests (liens, images, parité EN/FR, SVG, WebP, poids, données privées, liens externes) et workflow GitHub Actions
2. `ad68d78` .gitignore, suppression du .pyc commité par erreur
3. `056c8bf` Schéma EN et FR : 4 agents, « fiche projet → dépôt », flèche « oui » qui ne coupe plus « AU MATIN », étiquette 1 décollée
4. `04c77f0` Test : mêmes chiffres dans les deux README
5. `dacecf8` README EN et FR réécrits (voir ci-dessous)

## Suivi des critiques

| # | Critique | Statut |
|---|---|---|
| A1 | Accueil FR remplacé par une page unique | Fait : le README FR pointe vers /portfolio/, qui correspond au texte. À valider par Anthony : relire la section « Ce qu'on trouve sur le site » quand la refonte de l'accueil FR sera finie |
| A2 | « 14 agents » (le site en montre 13) | Fait : le chiffre qui varie est retiré |
| A3 | « 25 projets » (le site en montre 26) | Fait dans le README. À valider par Anthony : demo.fr.webp montre encore « 25 projets » (voir A17) |
| A4 | « Six agents » de nuit, cinq nommés | Fait, d'après la page Agents en ligne : « Every week, four agents… quality, security, performance and accessibility… 6 a.m. email ». Le README et le schéma disent maintenant 4 agents chaque semaine. **À valider par Anthony** : l'ancien texte disait 6 agents chaque nuit de 22 h à 4 h ; c'est le site qui fait foi ici |
| A5 | Légende FR sous la mauvaise vidéo | Fait |
| A6 | `.claude/settings.json` public sur revue-0212 | À valider par Anthony : ce fichier de session vient de ton commit 977fccb et n'est pas sur main ; ne pas le fusionner, et supprimer la branche après la revue |
| A7 | Liens Drive dans l'historique | À valider par Anthony (geste ci-dessous) ; l'historique n'est pas réécrit |
| A8 | « Un clic ouvre le dépôt » (faux) | Fait (README et schéma) |
| A9 | Description GitHub | Proposée ci-dessous |
| A10 | Nom à moitié français | Proposé ci-dessous, à valider |
| A11 | Deux topics seulement | Proposés ci-dessous |
| A12 | Pas de licence | Fait : mention « tous droits réservés » dans les deux README. À valider par Anthony (autre choix possible : CC BY-NC pour les médias) |
| A13 | Aucun résultat chiffré | Non fait : aucun chiffre prouvé dans le dépôt, et Lighthouse n'a pas pu tourner ici (cdnjs bloqué par le proxy). Une section « Limits » le dit |
| A14 | Ni « pourquoi » ni limites | Fait (sections Why / Pourquoi et Limits / Limites). À valider par Anthony : la phrase « Why » est de moi |
| A15 | Code privé dit en dernière ligne | Fait : note en tête. Lien vers des dépôts publics liés non fait (leur existence n'a pas pu être vérifiée) |
| A16 | GSAP sans repli, formulation CSP | Formulation CSP : fait (vérifiée sur l'en-tête). Repli GSAP : geste de production ci-dessous |
| A17 | Aperçus petits et saccadés | Non fait : la refonte de l'accueil FR est en cours aujourd'hui, une nouvelle capture serait vite périmée. À refaire avec Playwright une fois la refonte stabilisée |
| A18 | Les deux aperçus ne montrent pas les mêmes écrans | En partie : chaque légende décrit maintenant sa propre vidéo ; tourner le même scénario dans les deux langues reste à faire avec A17 |
| A19 | Branche `refonte` obsolète | Geste proposé ci-dessous |
| A20 | .pyc commité, pas de .gitignore | Fait |
| A21 | Pas de CI sur main | Fait sur revue-0212 (badge prêt pour main). Test de parité des chiffres EN/FR ajouté. L'exclusion de `.claude/` est gardée (fichier de session, hors main). Pas de test qui compare au site en ligne : ses chiffres changent, ils ont été retirés du README. Fusion dans main : à valider par Anthony |
| A22 | Messages de commit FR/EN mélangés | Non fait pour l'historique (interdit de le réécrire) ; les nouveaux commits sont en anglais |
| A23 | Plusieurs identités d'auteur | Non fait : un .mailmap publierait les adresses e-mail |
| A24 | Anglais calqué sur le français | Fait (« after my yes », « Using it », « replay the site » reformulés ; l'agent « client search » n'apparaît plus sur la page des agents de nuit) |
| A25 | Alt et libellés incohérents | Fait |
| A26 | Légende après le bloc replié | Fait |
| A27 | Chevauchements dans le schéma | Fait pour les chevauchements. Numérotation par flux : non fait (changement de fond, à valider) |
| A28 | Homepage non canonique | Proposée ci-dessous |
| A29 | Historique lourd (anciens GIF) | Non fait : réécrire l'historique de main est exclu |
| A30 | Ni release ni issues | Proposé ci-dessous, à valider |
| A31 | URL de la maquette dans le premier commit | À valider par Anthony (geste ci-dessous) |
| A32 | Ton très familier de l'accueil FR | À valider par Anthony ; le README FR pointe maintenant vers /portfolio/ |
| A33 | Comparaison avec d'autres vitrines | En partie : badge CI, licence, limites, tests. Il manque encore des résultats Lighthouse (A13) |

## Réglages GitHub proposés (non appliqués)

- **Description** : `Showcase of ingevision.cloud, my website built and maintained by AI agents. Code private.`
- **Site (homepage)** : `https://ingevision.cloud/en/?p=ce-site`
- **Topics** : `portfolio`, `showcase`, `personal-website`, `ai-agents`, `claude-code`, `gsap`, `nginx`, `playwright`, `bilingual`
- **Nom** (facultatif) : `ingevision-site-showcase`. GitHub redirige l'ancienne URL, mais il faut mettre à jour le lien depuis la fiche projet du site
- **Issues** : les activer pour qu'on puisse signaler un lien cassé. **Release** : poser un tag `site-v78` sur main après la fusion

## Gestes de production à valider

1. Fusionner `revue-0212` dans main **sans** `.claude/settings.json` (par exemple `git checkout main && git merge --squash revue-0212 && git rm --cached .claude/settings.json`, puis committer), puis supprimer les branches `revue-0212`, `refonte` et `claude/revue-ce-site-showcase-4anxbx`.
2. Google Drive : retirer le partage public des deux vidéos citées dans les anciens commits (c38e561 à 482e19f), ou les supprimer.
3. Maquette : vérifier que l'URL `projets.ingevision.cloud/design/…` du premier commit est bien derrière le mot de passe, ou la supprimer.
4. Site : héberger GSAP sur ingevision.cloud plutôt que sur cdnjs (si cdnjs est inaccessible, la page /en/ reste vide), puis retirer `https://cdnjs.cloudflare.com` de `script-src`.
5. Une fois l'accueil FR stabilisé : refaire `docs/demo.webp` et `docs/demo.fr.webp` avec Playwright sur le site réel, au même scénario dans les deux langues, en 1200 px et à 8 images/s ou plus, sous 1 Mo.
6. Publier un rapport Lighthouse daté des pages /en/ et /en/portfolio/ pour remplir la section Limits / Results.
