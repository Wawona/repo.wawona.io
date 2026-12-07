# Agent notes

## Learn loop (always)

Before coding, read `.cursor/skills/repo-wawona-io-priors/SKILL.md` and the
matching skill. Rule: `.cursor/rules/repo-wawona-io-agent-learn.mdc`.

New incident or "never do X": write it into a skill in the **same** change
(skill `repo-wawona-io-learn`). Do not leave the learning only in chat.

## Product boundaries

**Sileo / jailbreak only.** `/search/` lists `iphoneos-*` packages: Mode B
Wawona, tweaks, and native Wayland clients for jailbroken iOS. APT source is
`https://repo.wawona.io/`. `/jailbreak/` and `/deb/` bookmark into `/search/`.
`/termux/` and `/wasm/` are retired redirects. This host does **not** publish
wasm for `wpm` and does **not** support Termux.
See `.cursor/rules/repo-wawona-io-channels.mdc` and skill
`repo-wawona-io-catalogs`.

Every `.deb` needs GitHub-queryable maintainers.
See `.cursor/rules/repo-wawona-io-maintainers.mdc` and
`python3 scripts/check-packages.py` (add `--offline` for flake checks).

Ports: `.cursor/rules/repo-wawona-io-ports.mdc`. Upstream name and version;
`homepage` + `source` on every package. Never invent `0.1.0` for a new port.

Canonical Wawona docs: https://github.com/Wawona/Wawona/blob/development/docs/mode-a-b.md
