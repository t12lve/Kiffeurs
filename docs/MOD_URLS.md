# KiFFEURS — Published Mod URLs & Hoster Registry

Modeled after ShutterSix's `docs/MOD_URLS.md` — single source of truth for all public pages, videos, and mod host listings for **KiFFEURS** (latest release: `v1.0.0`, published `2026-12-27`).

## Live Official Channels

| Platform | URL | Status / Notes |
| :--- | :--- | :--- |
| **GitHub Repo** | https://github.com/t12lve/Kiffeurs | `PUBLIC` · GPL-3.0-or-later |
| **GitHub Release (`v1.0.0`)** | https://github.com/t12lve/Kiffeurs/releases/tag/v1.0.0 | Live (`Kiffeurs-Setup-v1.0.0.exe`, `Kiffeurs.zip`, `SHA256SUMS.txt` — ready to also attach `Kiffeurs-v1.0.0-Installer.zip` + launch video link) |
| **GitHub Pages (3D Site FR/EN)** | https://t12lve.github.io/Kiffeurs/ | Live (`main` / `/docs`, interactive 29-jewel 3D vault + 110-piece catalog + YouTube launch film) |
| **YouTube Launch Film** | https://youtu.be/mwYJzYPtdhc | Live (`0:56`, full URL: `https://www.youtube.com/watch?v=mwYJzYPtdhc`) |

## Mod Hosters (Ready to Publish — ShutterSix 7-Platform Stack)

| Platform | URL | Upload File | Gallery & Video | Automation Target |
| :--- | :--- | :--- | :--- | :--- |
| **gta6-mods.fr** | *(pending)* | `dist\Kiffeurs-v1.0.0-Installer.zip` (`10.68 MiB`) | `promo/hook/01..10.jpg` *(or pure non-AI Option A)* + YouTube `mwYJzYPtdhc` | Manual upload |
| **gta6mods.site** | *(pending)* | `dist\Kiffeurs-v1.0.0-Installer.zip` (`10.68 MiB`) | `promo/hook/01..10.jpg` (`10/10`) + YouTube `mwYJzYPtdhc` | Add `.gta6mods/mod.yml` + OIDC workflow after mod ID assigned |
| **ViceMods** | *(pending)* | Evergreen `/releases/latest` *(or `Kiffeurs-v1.0.0-Installer.zip`)* | `promo/hook/01..10.jpg` (`10/10`) + YouTube `mwYJzYPtdhc` | Enable **GitHub Release Sync** → `t12lve/Kiffeurs` |
| **LibertyCity.net** | *(pending)* | `dist\Kiffeurs-v1.0.0-Installer.zip` (`10.68 MiB`) | `promo/hook/01..10.jpg` (`10/10`) + YouTube `mwYJzYPtdhc` | Optional `LIBERTYCITY_AGENT_KEY` CI after file ID assigned |
| **gta6modding.net** | *(pending)* | `dist\Kiffeurs-v1.0.0-Installer.zip` (`10.68 MiB`) | `promo/hook/01..10.jpg` (`10/10`) + YouTube `mwYJzYPtdhc` (BBCode `0` bare URLs) | Manual update |
| **gtaviki.com** | *(pending)* | Evergreen `https://github.com/t12lve/Kiffeurs/releases/latest` | Top `6/6` (`promo/hook/01..06.jpg`) + YouTube `mwYJzYPtdhc` | Evergreen `/releases/latest` |
| **gta6repo.com** | *(pending)* | GitHub Release `v1.0.0` Auto-Sync | `promo/hook/01..10.jpg` (`10/10`) + YouTube `mwYJzYPtdhc` | Claim under `@t12lve` (**Verified Creator** + **GitHub Auto-Sync**) |

> *Note on **aVIary (`aviary.at`)**:* ShutterSix is indexed in aVIary as a standalone `.asi`; check whether aVIary supports VISE `packages\` mods before submitting a registry PR.
