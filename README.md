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
- **Upstream PR (open)** [TauCetiProject/TauCeti#71515](https://github.com/TauCetiProject/TauCeti/pull/71515) — feat(Combinatorics/Enumerative/CdIndex): prove Bayer–Billera dimension theorem (2026-12-27)
- **Upstream PR (open)** [TauCetiProject/TauCeti#71506](https://github.com/TauCetiProject/TauCeti/pull/71506) — feat(Probability/MarkovChain): regenerative variance via Poisson equation and vanishing criterion (2026-12-27)
- **Upstream PR (open)** [TauCetiProject/TauCeti#71480](https://github.com/TauCetiProject/TauCeti/pull/71480) — feat(Probability/Approximation/Poisson): prove Poisson approximation for the birthday problem (2026-12-27)
- **Upstream PR (open)** [TauCetiProject/TauCeti#71467](https://github.com/TauCetiProject/TauCeti/pull/71467) — feat(Analysis/NeuralNetwork/ModernHopfield): prove one-step retrieval and stored-pattern contraction (2026-12-27)
- **Upstream PR (open)** [TauCetiProject/TauCeti#71494](https://github.com/TauCetiProject/TauCeti/pull/71494) — feat(Probability/MarkovChain): integrable harmonic functions are constant (2026-12-27)
- **Commit** [omimibot/toolbench@024cc57](https://github.com/omimibot/toolbench/commit/024cc57481fa3dce5a2c1cf0e5133dc9a796985e) — feat(crypto,ui): harden JWT/X.509/Protobuf/cURL tools and add persistent EN/中文 MD3 UI toggle (2026-12-26)
- **Commit** [omimibot/unpackguard@01e2763](https://github.com/omimibot/unpackguard/commit/01e276399cf0dc13784720105947e0e75a791c6f) — chore(ci): streamline core Linux/Windows CI and drop macOS targets (2026-12-24)
- **Commit** [omimibot/waitkit@7981fbb](https://github.com/omimibot/waitkit/commit/7981fbbfb0329eb4b2d533f59256cccfef007e87) — chore(ci): streamline core Linux/Windows CI and drop macOS targets (2026-12-24)
<!-- ACTIVITY:END -->
