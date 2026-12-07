# Production skills

The media repository contains four project-scoped Codex skills under `.agents/skills/`. The master prompt and the owner's current gate control when each is used.

| Skill | Purpose | Source and terms |
|---|---|---|
| remocn | Select individual motion treatments for a later approved video | Upstream Remocn, MIT. The license accompanies the installed skill. |
| corex-storytelling | Turn approved static frames into a timed Gate C proposal | Written for this project |
| corex-infographic | Plan Gate A and review approved Gate B frame production | Written for this project |
| corex-motion-qa | Check exported visuals, audio, captions, technical formats and approval fidelity | Written for this project |

Use the session's existing official Remotion plugin for Remotion API, render and Studio guidance. Remocn is a separate motion-component reference. Corex uses its own source screenshots, approved copy, timing and brand treatment. Evaluate individual components and their transitive dependencies when a particular approved scene requires them.

## Source review and installation

Reviewed the upstream README, plugin metadata, agent skill installation guide, product-demo guide, skill contents and MIT license on 30 November 2026. The upstream Codex-specific installation is `npx skills add Remocn/remocn --skill remocn -a codex`. This workspace uses a manual installation of that exact skill directory and its license at Git revision `0e00a41c27f399f2aafeee770fa752b7e0825d8a`. It contains Markdown only. No registry components or external MCP service were needed at kickoff. [Repository at the pinned revision](https://github.com/Remocn/remocn/tree/0e00a41c27f399f2aafeee770fa752b7e0825d8a) · [Upstream install instructions](https://remocn.dev/docs/getting-started/agent-skill)

Commands run for the verified checkout and installation from the media project directory:

```bash
git ls-remote https://github.com/Remocn/remocn.git HEAD
git clone --depth 1 https://github.com/Remocn/remocn.git /tmp/corex-remocn-src
git -C /tmp/corex-remocn-src rev-parse HEAD
cp -R /tmp/corex-remocn-src/plugins/remocn/skills/remocn .agents/skills/
cp /tmp/corex-remocn-src/LICENSE .agents/skills/remocn/LICENSE
sha256sum .agents/skills/remocn/SKILL.md
```

For a future reinstall, fetch the pinned revision and confirm that `rev-parse HEAD` matches it before copying into an empty destination. The installed SKILL.md SHA-256 is `e87b686cace95c17e33eb194759800603379aab5b1bf402715e61f891c902c7a`.

The SkillDB Product Demo Video page exposes a catalog download command and a workflow that uses cloud TTS, hosted assets and recreated app UI. A redistribution license for the skill text could not be verified on that page. The project uses original storytelling instructions and retains authentic screenshots. [SkillDB listing](https://skilldb.dev/skills/marketing-video-skills/product-demo-video)

## Discovery check

From this media repository, the MIT-licensed Vercel skills CLI 1.9.1 listed all four skills as project skills for Codex. It ran with npm install scripts disabled and package files cached in /tmp.

```bash
DO_NOT_TRACK=1 npm exec --cache /tmp/corex-skills-npm-cache --ignore-scripts --yes --package skills@1.9.1 -- skills list --agent codex
```

The active hosted session did not hot-load project skills into its executor catalog. A separate Codex app-server discovery probe encountered its read-only runtime state directory. The local CLI listing verifies discovery by project path; activation in a newly opened interactive Codex session has not been tested. In this session, the producer can read the corresponding SKILL.md directly at the relevant gate.
