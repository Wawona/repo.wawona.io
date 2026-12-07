# Wawona Repo

Hosted at [repo.wawona.io](https://repo.wawona.io)

## Sileo / jailbreak only

This host is the **Sileo APT** for jailbroken iOS. It publishes Mode B Wawona
(Sileo `.deb` / TrollStore `.tipa`), Wawona tweaks, and native Wayland clients
that run with Wawona on jailbreak. **Not** App Store. **Not** Termux. **Not**
a wasm package host.

| Path / artifact | Audience | Contents |
|-----------------|----------|----------|
| **`/search/`** | Humans | Sileo packages (`iphoneos-*` only) |
| **`/` APT** (`Packages`, `debs/`) | Jailbreak APT clients | Source URL `https://repo.wawona.io/` |
| **`/jailbreak/`**, **`/deb/`** | Humans | Bookmarks into `/search/` |
| **`/termux/`**, **`/wasm/`** | Retired | Redirect to `/search/` |
| **Mode B `.deb` / `.tipa`** | Jailbroken iOS | Full **Wawona Mode B**. Never App Store |

Architectures in `Packages`: `iphoneos-arm64` (rootless), `iphoneos-arm`
(rootful), optional `iphoneos-arm64e` (RootHide). No `aarch64` Termux rows.

Do not rank iOS package managers in UI copy. They are interchangeable APT clients.

Plan: [mode-a-b.md](https://github.com/Wawona/Wawona/blob/development/docs/mode-a-b.md),
[wawona-ios-mode-b-channels](https://github.com/Wawona/Wawona/blob/development/docs/agent-rules/wawona-ios-mode-b-channels.md).

Agents: read `.cursor/skills/repo-wawona-io-priors/SKILL.md` before editing.
Write new catalog learnings into those skills (rule `repo-wawona-io-agent-learn`).
