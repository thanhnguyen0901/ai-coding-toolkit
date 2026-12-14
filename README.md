# AI Coding Toolkit

Set up Codex in a Git repository or a folder of sibling repositories with one prompt. The [vibe-init skill](skills/vibe-init/SKILL.md) inspects the project, writes a short `AGENTS.md`, and creates scoped workflows for implementation, debugging, impact analysis and diagrams.

Install once per machine. Setup runs in your Codex session and uses your usual Codex allowance. No separate API key, GitHub MCP server, or background service is required.

## Quick start

1. Open Codex in VS Code and send this prompt.

   ```text
   $skill-installer Install https://github.com/thanhnguyen0901/ai-coding-toolkit/tree/main/skills/vibe-init as a user skill.
   ```

2. Open your Git root or the parent folder containing your repositories. Type `/skills` to check that `vibe-init` is available. Restart Codex if needed.
3. Send `$vibe-init preview` to inspect the proposed files, detected stack, and build commands without writing files.
4. Send `$vibe-init` to create missing files. Review them before committing, then start a new Codex session in the project.

## Multiple repositories in VS Code

Open the parent directory as a single folder. Keep the toolkit clone elsewhere. With two or more immediate Git roots, preview covers all roots automatically. Use explicit workspace mode even with a single child to keep configuration at the parent.

1. Send `$vibe-init workspace local preview`. Check the repository count and evidence. No files should change.
2. Send `$vibe-init workspace local`. Inspect the parent AGENTS.md, .ai/repository-map.md, .ai/repositories/ and .agents/skills/. Child working trees should be unchanged.
3. Start a new session. Try `$vibe-impact Trace the product search request across repositories`. If project skills are missing from the picker, reference the matching SKILL.md under .agents/skills/ directly.

To upgrade an installed copy, ask Codex to compare the entire installed vibe-init directory against [main](skills/vibe-init), back up local edits outside skill directories and update the existing location. Avoid duplicate copies. Restart Codex.

## Optional tools

- Install the [diagram-design skill](skills/diagram-design/SKILL.md) once for richer diagrams with evidence. Send `$skill-installer Install https://github.com/thanhnguyen0901/ai-coding-toolkit/tree/main/skills/diagram-design` before setup. Try `$diagram-design Draw the search request as a Mermaid sequence diagram`. Setup creates a lightweight fallback when no user copy is available.
- [Graphify](https://github.com/Graphify-Labs/graphify) helps with repeated dependency queries. Install separately with `uv tool install graphifyy` if approved. Check `graphify extract --help` before indexing. Use code-only mode, limit inputs and keep output outside child repos. Treat graphs and logs as private project data.
- Prefer the existing [Playwright](https://github.com/microsoft/playwright) test suite for UI changes. Setup does not install extensions or MCP servers.

## Choose a setup mode

| Prompt | Expected behavior |
| --- | --- |
| `$vibe-init preview` | Show the plan and any conflicts without writing files. |
| `$vibe-init minimal` | Create only AGENTS.md if missing. |
| `$vibe-init` | Create the project guide and missing workflow skills if missing. |
| `$vibe-init Planned stack: .NET 8, React, PostgreSQL` | Record the intended stack in an empty Git repo without inventing commands. |

## What gets created

| File | Purpose |
| --- | --- |
| `AGENTS.md` | Describe the layout, conventions, and commands supported by repository evidence. |
| `.agents/skills/vibe-feature/SKILL.md` | Map acceptance criteria to implementation steps and tests. |
| `.agents/skills/vibe-fix/SKILL.md` | Reproduce a defect, trace its cause, and check for regressions. |
| `.agents/skills/vibe-impact/SKILL.md` | Trace consumers and contracts across affected roots. |
| `.agents/skills/diagram-design/SKILL.md` | Generate an evidence-based diagram when the user-level diagram skill is absent. |
| `.ai/repository-map.md` and `.ai/repositories/<child>.md` | Route workspace tasks to the relevant repositories in standard workspace mode. |

Try these prompts in separate tasks after setup.

```text
$vibe-feature Add product search by name. Show an empty state when nothing matches.
```

```text
$vibe-fix Changing filters on page 3 should reset the product list to page 1.
```

## Verify the result

For each Git root, run `git status --short -uall` before and after setup. Inspect new files directly because plain `git diff` omits untracked files. Compare suggested commands with project manifests and CI workflows. Setup does not run those commands.

The skill instructs Codex to skip existing files and symlinks, leave application code untouched, and avoid installs, staging, and commits. Run it twice in a test repo to check that the second pass leaves files unchanged. To refresh an existing guide after scaffolding, request a separate edit.

This is a Markdown workflow interpreted by Codex. Results can vary across sessions. Graphify is optional and is never installed by this workflow.

## Manual installation

If the installer is unavailable, clone the toolkit outside your target project. Choose one method and keep any existing installation intact.

### macOS and Linux

```bash
git clone https://github.com/thanhnguyen0901/ai-coding-toolkit.git &&
mkdir -p "$HOME/.agents/skills" &&
test ! -e "$HOME/.agents/skills/vibe-init" &&
test ! -L "$HOME/.agents/skills/vibe-init" &&
cp -R ai-coding-toolkit/skills/vibe-init "$HOME/.agents/skills/"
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

## Test repository discovery

From the toolkit checkout, run `python -m unittest discover -s tests -v` with Python 3 and Git on PATH. The suite creates temporary Git repositories and a linked worktree. To inspect an actual folder, run `python skills/vibe-init/scripts/discover.py /path/to/repos --workspace`. The command prints the setup scope. Run the Codex skill to preview or generate the project guidance.
