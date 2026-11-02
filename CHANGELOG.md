# Changelog

One section per release, newest first. `./install.sh upgrade` prints the sections between the installed version and
the one it moves to, so say here what an upgrade does to a running install: a model pin that changes (the model
reloads during the upgrade), new weights to download, a component bumped, a new question, anything to do by hand.

## Unreleased

- `./install.sh update` (and so `upgrade`) no longer restarts anything before the new hub image is built. When the
  generated config changed, it used to recreate the hub right away on the outgoing release's image, which then
  migrated the database to its own schema: one extra restart on an upgrade, and a crash-looping hub after a
  downgrade. Going back to 1.0.1 or 1.0.0 runs their installer, which still has the old order. To go back to one of
  them, stop the hub, restore a database backup from that release, then run
  `git checkout v1.0.x && docker compose build hub && ./install.sh update`.
- Docs: switching models and shutting everything down (README, docs/INSTALL.md).

Versions follow [semantic versioning](https://semver.org): a major release may need a step by hand (it says which).

## 1.0.1 (2026-11-01)

What the upgrade does: rebuilds the hub and the benchmark runner images and restarts the hub. The running model is
not reloaded and nothing is downloaded. The database is backed up, then migrated (schema v10). Nothing to do by hand.

- Dashboard themes, built from popular editor themes. The new default is Dracula At Night; the others are One Dark
  Pro Night Flat, Dracula, Atom One Dark, Theme Darker, Monokai Night, Cobalt2, Andromeda, Aura Dark, Doki SAO Asuna,
  Cyberpunk Scarlet Protocol, NarutoDark, Lunar Pink Satellite and the original Violet.
  - Each user picks a theme on the Account page; picking one previews it at once.
  - An admin sets the default for everyone else in Settings → Hub.
- Quality now thinks by default: agent work needs it (Terminal-Bench: 19 of 53 tasks solved without thinking,
  31–34 with). If an admin already set Quality's thinking default, that setting stays. Clients can still choose
  per request, with `quality-thinking`, `reasoning_effort` or `enable_thinking`.
- Benchmarks:
  - Fixed: the Knowledge and Reasoning suites ran with thinking off whenever the model's default was off, so
    "BBH" and "BBH, thinking off" measured the same thing. They now ask for thinking explicitly.
  - New per-run option: Terminal-Bench thinking (on, off, or the model's default).
  - New per-run option: double the agents' time limits.
  - Runs are compared only with runs that used the same settings. Results from 1.0.0 no longer appear in Compare;
    they are still in History.
- Fixed: on the Account page, text fields and selects overflowed their cards.
- A footer on every signed-in page names the installed version, with links to the repository and its release.

## 1.0.0 (2026-10-31)

First public release.

- Two modes on one DGX Spark, switched from the dashboard or the API: Fast (Qwen3.6-35B-A3B NVFP4, vLLM) and
  Quality (Qwen3.8-Flash-Next NVFP4, b12x kernels); a third, Custom, from a reviewed recipe.
- OpenAI-compatible gateway with per-user API keys, roles, per-key concurrency limits, usage history.
- Dashboard with password + authenticator-app sign-in, Grafana with alerts to ntfy, optional Arcane, chat-ui and
  embeddings.
- Benchmarks page: speed, Terminal-Bench 2.0, knowledge and reasoning tests, compared across models.
- Installer (`./install.sh`): local, Tailscale or public access, local CA or Let's Encrypt, host hardening.
- Versioned releases: the hub checks once a day for a newer release; `./install.sh upgrade` applies it, backs up
  the database first and offers to go back if the new release fails to start.
