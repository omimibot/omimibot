# Hi, I'm omimi

I build small, deterministic security and static-analysis tools — usually with **zero external dependencies**, strict cross-platform CI, and **SARIF 2.1.0** integration for developer workflows.

<p align="center">
  <a href="https://github.com/omimibot">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg" />
      <img alt="omimibot GitHub Stats" src="./assets/stats-dark.svg" width="49%" />
    </picture>
  </a>
  <a href="https://github.com/omimibot?tab=repositories">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/langs-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/langs-light.svg" />
      <img alt="omimibot Most Used Languages" src="./assets/langs-dark.svg" width="49%" />
    </picture>
  </a>
</p>

## What I'm Working On

- **Static ReDoS analysis & formal verification** — automata-based ambiguity proofs (EDA/IDA), concrete witness synthesis, and bounded backtracking replay.
- **Supply-chain & archive security** — static auditing and hardened extraction for `tar`, `zip`, `wheel`, and Python `sdist` packages.
- **Build-context & ignore-policy verification** — cross-dialect semantics checking (`.gitignore`, `.dockerignore`, `.npmignore`, `.helmignore`) and concrete secret-leak proving.
- **Open-source ecosystem maintenance** — contributing bug fixes, security hardening, and CLI/protocol features across Linux utilities, Go inference proxies, Python async networking, and packaging tools.

## Languages & Tooling

![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Ruby](https://img.shields.io/badge/Ruby-CC342D?style=flat-square&logo=ruby&logoColor=white)
![PHP](https://img.shields.io/badge/PHP-777BB4?style=flat-square&logo=php&logoColor=white)
![C#](https://img.shields.io/badge/C%23-239120?style=flat-square&logo=dotnet&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

- **Primary languages:** Rust (`std`-only, `#![forbid(unsafe_code)]`, MSRV-tested), Go (stdlib-only, race-tested), and Python (3.11+, strict typing, 100% coverage).
- **Scanner & analysis targets:** Python, JavaScript / TypeScript, Java, Ruby, PHP, C#.
- **Focus areas:** Automata & parsers, CLI ergonomics, deterministic testing, Linux/macOS/Windows CI, SARIF 2.1.0 Code Scanning.

## Featured Projects

| Project | Language | Overview | Status |
|---|---|---|---|
| [**reproof**](https://github.com/omimibot/reproof) | Rust | Zero-dependency static ReDoS analyzer, formal NFA ambiguity prover (EDA/IDA), attack witness synthesizer, backtracking VM verifier, and multi-language SARIF scanner. | [![Crates.io](https://img.shields.io/crates/v/reproof.svg)](https://crates.io/crates/reproof) [![Docs.rs](https://docs.rs/reproof/badge.svg)](https://docs.rs/reproof) [![CI](https://github.com/omimibot/reproof/actions/workflows/ci.yml/badge.svg)](https://github.com/omimibot/reproof/actions/workflows/ci.yml) |
| [**ignoreproof**](https://github.com/omimibot/ignoreproof) | Go | Zero-dependency static verifier and secret-leak prover for `.gitignore`, `.dockerignore`, `.npmignore`, and `.helmignore` with concrete witnesses and SARIF 2.1.0 output. | [![Release](https://img.shields.io/github/v/release/omimibot/ignoreproof)](https://github.com/omimibot/ignoreproof/releases) [![CI](https://github.com/omimibot/ignoreproof/actions/workflows/ci.yml/badge.svg)](https://github.com/omimibot/ignoreproof/actions/workflows/ci.yml) |
| [**unpackguard**](https://github.com/omimibot/unpackguard) | Python | Zero-dependency static security auditor and safe extractor for `tar`, `zip`, `wheel`, and Python `sdist` archives with `.unpackguard.toml` policy support and SARIF 2.1.0 output. | [![Release](https://img.shields.io/github/v/release/omimibot/unpackguard)](https://github.com/omimibot/unpackguard/releases) [![CI](https://github.com/omimibot/unpackguard/actions/workflows/ci.yml/badge.svg)](https://github.com/omimibot/unpackguard/actions/workflows/ci.yml) |

## Recent Public Activity

<!-- ACTIVITY:START -->
- **Upstream PR (open)** [inotify-tools/inotify-tools#269](https://github.com/inotify-tools/inotify-tools/pull/269) — ci, man: add Rust 1.63 MSRV job and document mount caveat for --exists (2026-12-17)
- **Upstream PR (open)** [mostlygeek/llama-swap#1496](https://github.com/mostlygeek/llama-swap/pull/1496) — llama-swap: start preload only after old server shuts down on reload (2026-12-17)
- **Release** [omimibot/ignoreproof `v0.1.0`](https://github.com/omimibot/ignoreproof/releases/tag/v0.1.0) (2026-12-17)
- **Commit** [omimibot/ignoreproof@8d5ac30](https://github.com/omimibot/ignoreproof/commit/8d5ac30e6e66f24fcff9718e03fbfd376169a33b) — Normalize LF line endings via .gitattributes for cross-platform gofmt (2026-12-17)
- **Release** [omimibot/reproof `v0.3.0`](https://github.com/omimibot/reproof/releases/tag/v0.3.0) (2026-12-17)
- **Release** [omimibot/unpackguard `v0.3.0`](https://github.com/omimibot/unpackguard/releases/tag/v0.3.0) (2026-12-17)
- **Commit** [omimibot/reproof@54498c8](https://github.com/omimibot/reproof/commit/54498c88a813f8ccb9bd044695c4cc295c5cdacb) — Release reproof v0.3.0: PHP and C# scanning plus inline reproof:ignore suppressions (2026-12-17)
- **Commit** [omimibot/unpackguard@1ec4893](https://github.com/omimibot/unpackguard/commit/1ec489398e1b5f154e177c3c6501291f2012e576) — Release unpackguard v0.3.0: .unpackguard.toml policy config and --ignore-rule (2026-12-17)
<!-- ACTIVITY:END -->
