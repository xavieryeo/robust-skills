# robust-skills

Engineering skills for Rust, Linux, PTY correctness, security, and independent verification. Published as an [APM package](https://github.com/microsoft/apm), with one editable source under `.apm/skills/`.

The package contains 23 specialist skills and an [engineering skill routing index](.apm/skills/engineering-skill-routing/SKILL.md). The [historical failure analysis skill](.apm/skills/historical-failure-analysis/SKILL.md) carries the reference knowledge used by the other skills. Shared guidance is independent of the consuming repository and assistant. Each project defines its own scope, architectural boundaries and test priorities in its project instructions. Rust, Linux and PTY guidance remains domain-specific; named upstream projects remain technical examples and evidence sources.

## Use in a project

Install APM in your Python environment (Python 3.11 or later):

```sh
python -m pip install apm-cli==0.39.3
apm install xavieryeo/robust-skills#v0.1.1 --target codex,claude
```

Record `targets: [codex, claude]` in the consuming project's `apm.yml` to preserve the selection on future installs. Commit that manifest and the generated `apm.lock.yaml`. The manifest selects a release; the lockfile records the resolved commit and file hashes.

On subsequent clones and in CI:

```sh
apm install --frozen
apm audit --ci
```

APM installs Codex skills into `.agents/skills/` and Claude skills into `.claude/skills/`, and rewrites cross-skill links to resolve within the installed package. Keep `apm_modules/` alongside those generated directories. Link your project instructions to `.agents/skills/engineering-skill-routing/SKILL.md` and select only the relevant specialist skills. The package does not install a shared project doctrine or replace your root `AGENTS.md` / `CLAUDE.md`.

Treat the installed directories as generated output. To change a shared skill, edit this repository and release a new version. To update a consumer, change its dependency ref, run `apm install`, review the lockfile and deployed changes, and commit the new manifest and lockfile together.

## Develop the package

Edit `.apm/skills/<name>/SKILL.md` and its supporting files. Preserve relative links between skills and their knowledge files. The routing index is a skill so APM deploys it alongside the specialists.

```sh
python tools/check_skills.py
apm install --target codex,claude
python tools/check_skills.py --installed .
apm audit --ci
```

You can also test a working copy from a separate consumer using `apm install ../robust-skills --target codex,claude`. Local-path dependencies are for development; use a release ref for a shared consumer manifest.

The package deliberately has no `targets:` restriction, so consumers choose their own supported assistants. This repository tests deployment to Codex and Claude. Its own lockfile and deployed directories are ignored: they are local validation output, and the package has no dependencies. Consumers must commit their lockfiles.

## Release

After validation, set the version in `apm.yml`, commit the change, and publish the matching Git tag (for example, `v0.1.1`). Do not move a published release tag; publish a new version for changes.

## Origin and license

In v0.1.0, the initial 23 specialist skills and reference knowledge were extracted unchanged from [xavieryeo/robust-pty at 9d70fa2](https://github.com/xavieryeo/robust-pty/tree/9d70fa271a390a31ceb8152ee908af28e38a2d10/.agents/skills). The former skill index became `engineering-skill-routing`, with package setup guidance and links added. Version 0.1.1 generalizes the shared guidance and moves project-specific policy into the consuming project's instructions. The routing evaluation notes are historical results carried from the original source; they do not evaluate the generalized descriptions.

[MIT](LICENSE), copyright 2026 xavieryeo.
