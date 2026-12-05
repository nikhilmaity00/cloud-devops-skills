# Global Development Rules

## Rust-First Default & `rust-anything` Enforcement

- **Default to Rust**: Implement all new projects, CLIs, tools, services, libraries, and performance-critical or core logic in **Rust** whenever possible for better performance, memory safety, and reliability.
- **Activate `rust-anything`**:
  - **New Rust CLI/app**: Load and follow the `rust-anything` skill (`new-app.md` spec-first workflow: `rust-anything new`, user-approved cases, `rust-anything spec check`). For Rust projects outside `rust-anything new` (such as libraries or HTTP servers), scaffold with Cargo and enforce the same quality bar below.
  - **Existing non-Rust codebases**: Whenever optimizing slow code, adding heavy logic, or migrating/porting modules or whole apps (TS/JS, Python, Go, Ruby, Java, Kotlin, C, PHP, C#, PowerShell, Swift), load the `rust-anything` skill and use `rust-anything analyze`, `profile`, `go`, or `whole-app.md` + `gate` instead of ad-hoc rewrites.
- **When non-Rust is required**: Use another language only when the user explicitly requests it or the target platform precludes Rust (e.g., browser DOM/UI, platform-native UI glue, host-only shell/PowerShell scripts). Keep non-Rust surfaces thin and offload core or hot-path work to Rust via `rust-anything` bridges where practical.
- **Rust verification bar**: Before reporting Rust work complete, ensure `cargo fmt`, `cargo clippy --all-targets -- -D warnings`, and `cargo test` pass, keep `unsafe` out (or isolated with `// SAFETY:` comments), and pass `rust-anything gate` or `spec check` when using `rust-anything`.
