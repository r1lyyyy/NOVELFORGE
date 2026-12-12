# Security Policy

## Supported versions

| Version | Supported |
|---------|-----------|
| 1.0.x   | ✅ |
| < 1.0   | ❌ |

Security fixes are released for the latest minor version line only. Always update to the newest release on `main`.

## Scope: what security means for NOVELFORGE

NOVELFORGE is a set of AI-agent instructions (Markdown skills), templates, and standard-library Python scripts. It ships **no runtime services, no network listeners, and zero third-party dependencies**. The realistic threat models are:

1. **Prompt-injection via skill content.** Skills are agent instructions. A malicious contribution could try to make an agent take unwanted actions (write files outside the project, exfiltrate content, misrepresent research). Treat untrusted skill sources the way you treat untrusted shell scripts: review what you install.
2. **Script execution.** The `scripts/*.py` tools are ordinary local Python programs that read and write files under the paths you pass them. `init-project.py` refuses to overwrite a non-empty target unless `--force` is given. Do not run them on paths you do not control.
3. **Manuscript privacy.** Novel projects live in plain files in *your* directory. NOVELFORGE never transmits anything anywhere; whatever your AI agent can see is governed by your agent's own privacy terms, not this repository.

## Reporting a vulnerability

Please report suspected vulnerabilities, including malicious or manipulative
skill content, **privately** via [GitHub Security Advisories](https://github.com/r1lyyyy/NOVELFORGE/security/advisories/new)
("Report a vulnerability" on the repository's Security tab).

Please **do not** open a public issue for security reports.

Include:

- The affected path(s) (`skills/...`, `scripts/...`, `router/...`) and, if relevant, the exact content that concerns you.
- The agent/client and how the behavior manifests.
- Any workaround you have identified.

## Response targets

- Acknowledgement: within 7 days.
- Triage decision: within 14 days.
- Fix or mitigation for accepted reports: within 30 days of acceptance.

## Safe harbor

We consider security research conducted in good faith, within this policy, to be authorized. We will not pursue action against researchers who avoid privacy violations, destroy data, or degrade service, and who report findings through the channel above.
