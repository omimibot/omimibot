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
- **Open-source ecosystem maintenance** — contributing bug fixes, security hardening, and CLI/protocol features across Linux utilities, Python async networking, and packaging tools.

## Languages & Tooling

![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Ruby](https://img.shields.io/badge/Ruby-CC342D?style=flat-square&logo=ruby&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

- **Primary languages:** Rust (`std`-only, `#![forbid(unsafe_code)]`, MSRV-tested) and Python (3.11+, strict typing, 100% coverage).
- **Scanner & analysis targets:** Python, JavaScript / TypeScript, Java, Ruby.
- **Focus areas:** Automata & parsers, CLI ergonomics, deterministic testing, Linux/macOS/Windows CI, SARIF 2.1.0 Code Scanning.

## Featured Projects

| Project | Language | Overview | Status |
|---|---|---|---|
| [**reproof**](https://github.com/omimibot/reproof) | Rust | Zero-dependency static ReDoS analyzer, formal NFA ambiguity prover (EDA/IDA), attack witness synthesizer, backtracking VM verifier, and multi-language SARIF scanner. | [![Crates.io](https://img.shields.io/crates/v/reproof.svg)](https://crates.io/crates/reproof) [![Docs.rs](https://docs.rs/reproof/badge.svg)](https://docs.rs/reproof) [![CI](https://github.com/omimibot/reproof/actions/workflows/ci.yml/badge.svg)](https://github.com/omimibot/reproof/actions/workflows/ci.yml) |
| [**unpackguard**](https://github.com/omimibot/unpackguard) | Python | Zero-dependency static security auditor and safe extractor for `tar`, `zip`, `wheel`, and Python `sdist` archives with SARIF 2.1.0 output. | [![CI](https://github.com/omimibot/unpackguard/actions/workflows/ci.yml/badge.svg)](https://github.com/omimibot/unpackguard/actions/workflows/ci.yml) |

## Recent Public Activity

<!-- ACTIVITY:START -->
- **Upstream PR (merged)** [inotify-tools/inotify-tools#268](https://github.com/inotify-tools/inotify-tools/pull/268) — inotifywait: add --oneshot --exists and --type options (2026-12-16)
- **Commit** [omimibot/unpackguard@3f89d7e](https://github.com/omimibot/unpackguard/commit/3f89d7ea03fdc3b6373a177dd5b584533dac11ff) — Enforce 100% coverage gate on Linux where POSIX dir_fd/FIFO exist (2026-12-16)
- **Commit** [omimibot/reproof@1b62f06](https://github.com/omimibot/reproof/commit/1b62f0616a5507c6a4f6ee491ed8346fe70fec5b) — Release reproof v0.2.0: {,n}, verbose mode, bytes patterns, and concatenation (2026-12-16)
- **Release** [omimibot/reproof `v0.1.0`](https://github.com/omimibot/reproof/releases/tag/v0.1.0) (2026-12-14)
- **Upstream PR (open)** [pypa/build#1333](https://github.com/pypa/build/pull/1333) — Fix sdist symlink-chain extraction bypass (#1265) (2026-12-14)
- **Upstream PR (open)** [agronholm/anyio#1547](https://github.com/agronholm/anyio/pull/1547) — Add `session` parameter to `TLSStream.wrap()` for TLS session resumption (2026-12-13)
<!-- ACTIVITY:END -->
