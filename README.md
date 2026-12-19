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
- **Commit** [omimibot/toolbench@f586a18](https://github.com/omimibot/toolbench/commit/f586a1858ef9243f7ee41b0003292fd407df2ef1) — chore(audit): harden server/safehttp/filesystem security, optimize hot paths, and add 84-route Playwright E2E suite (2026-12-19)
- **Commit** [omimibot/reproof@93509ea](https://github.com/omimibot/reproof/commit/93509ea50dda1e87e2b00d560418a7e555ec8ae0) — fix(html): normalize embedded template line endings across platforms (2026-12-17)
- **Commit** [omimibot/unpackguard@5d2d656](https://github.com/omimibot/unpackguard/commit/5d2d6565cff2e15aa3c78404a33c0ed970424507) — fix(cli): annotate format choices tuple for strict mypy (2026-12-17)
- **Release** [omimibot/unpackguard `v0.4.0`](https://github.com/omimibot/unpackguard/releases/tag/v0.4.0) (2026-12-17)
- **Release** [omimibot/ctfkit `v0.1.0`](https://github.com/omimibot/ctfkit/releases/tag/v0.1.0) (2026-12-17)
- **Release** [omimibot/siftlog `v0.3.0`](https://github.com/omimibot/siftlog/releases/tag/v0.3.0) (2026-12-17)
- **Commit** [omimibot/ctfkit@c0f4ff6](https://github.com/omimibot/ctfkit/commit/c0f4ff6a268906673e0f9da8aa339a8254cdc671) — Initial release of ctfkit v0.1.0: zero-dependency CTF forensics, carving, decoding, strings, entropy, and hashing CLI (2026-12-17)
- **Commit** [omimibot/siftlog@0db2adb](https://github.com/omimibot/siftlog/commit/0db2adb8931d5eb734408f0cd1dfaeb6efc08730) — Release siftlog v0.3.0: CTF log forensics, encoded flag hunter, attack IOC detector, and IP ranking (2026-12-17)
<!-- ACTIVITY:END -->
