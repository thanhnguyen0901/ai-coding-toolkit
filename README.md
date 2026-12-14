# AI Coding Toolkit

Set up Codex in a new or existing Git repository with one prompt. The [vibe-init skill](skills/vibe-init/SKILL.md) inspects the project, writes a short `AGENTS.md`, and creates two project-specific skills for feature work and bug fixes.

Install once per machine. Setup runs in your Codex session and uses your usual Codex allowance. No separate API key, GitHub MCP server, or background service is required.

## Quick start

1. Open Codex in VS Code and send this prompt.

   ```text
   $skill-installer Install https://github.com/thanhnguyen0901/ai-coding-toolkit/tree/main/skills/vibe-init as a user skill.
   ```

2. Open the root of your target Git repository. Type `/skills` to check that `vibe-init` is available. Restart Codex if needed.
3. Send `$vibe-init preview` to inspect the proposed files, detected stack, and build commands without writing files.
4. Send `$vibe-init` to create missing files. Review them before committing, then start a new Codex session in the project.

## Choose a setup mode

| Prompt | Expected behavior |
| --- | --- |
| `$vibe-init preview` | Show the plan and any conflicts without writing files. |
| `$vibe-init minimal` | Create only AGENTS.md if missing. |
| `$vibe-init` | Create the project guide and both workflow skills if missing. |
| `$vibe-init Planned stack: .NET 8, React, PostgreSQL` | Record the intended stack in an empty Git repo without inventing commands. |

## What gets created

| File | Purpose |
| --- | --- |
| `AGENTS.md` | Describe the layout, conventions, and commands supported by repository evidence. |
| `.agents/skills/vibe-feature/SKILL.md` | Map acceptance criteria to implementation steps and tests. |
| `.agents/skills/vibe-fix/SKILL.md` | Reproduce a defect, trace its cause, and check for regressions. |

Try these prompts in separate tasks after setup.

```text
$vibe-feature Add product search by name. Show an empty state when nothing matches.
```

```text
$vibe-fix Changing filters on page 3 should reset the product list to page 1.
```

## Verify the result

Run `git status --short -uall` before and after setup. Inspect new files directly because plain `git diff` omits untracked files. Compare suggested commands with project manifests and CI workflows. Setup does not run those commands.

The skill instructs Codex to skip existing files and symlinks, leave application code untouched, and avoid installs, staging, and commits. Run it twice in a test repo to check that the second pass leaves files unchanged. To refresh an existing guide after scaffolding, request a separate edit.

This is a Markdown workflow interpreted by Codex. Results can vary across sessions. Graphify is optional and is never installed by this workflow.

## Manual installation

If the installer is unavailable, clone the toolkit outside your target project. Choose one method and keep any existing installation intact.

### macOS and Linux

```bash
git clone https://github.com/thanhnguyen0901/ai-coding-toolkit.git &&
mkdir -p "$HOME/.agents/skills" &&
cp -Rn ai-coding-toolkit/skills/vibe-init "$HOME/.agents/skills/"
```

### Windows PowerShell

```powershell
git clone https://github.com/thanhnguyen0901/ai-coding-toolkit.git
if ($LASTEXITCODE -ne 0) { throw "Clone failed" }
New-Item -ItemType Directory -Force "$HOME/.agents/skills" | Out-Null
if (!(Test-Path "$HOME/.agents/skills/vibe-init")) {
    Copy-Item -Recurse ./ai-coding-toolkit/skills/vibe-init "$HOME/.agents/skills/"
}
```

Both methods copy the skill. To update, review upstream changes and compare the installed copy with the latest version before replacing it. Existing project files stay unchanged.
