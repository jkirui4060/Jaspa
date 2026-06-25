id: "policy-knowledge-persistence"
status: "Production"
version: "1.0.0"
owner: "Jonny"
dependencies: ["git"]
created: "2026-06-17"
last_updated: "2026-06-17"

---
# Policy: Knowledge Persistence

## Purpose
To ensure all operational knowledge, procedures, and architectural state are version-controlled, persisted to remote storage, and recoverable.

## Procedure
### 1. Artifact Updates
Whenever a Skill, Playbook, Policy, Project, or Memory artifact is modified, the following must occur:
- Stage the change: `git add <artifact_path>`
- Commit the change: `git commit -m "Update <artifact_name>"`
- Push the change: `git push origin main`

### 2. Session Closure
Before concluding any work session, the following checks are mandatory:
- Execute: `git status`
- Report: Any uncommitted changes or untracked files found.

### 3. Pre-Architectural Safety
Before performing any major architectural changes (structural changes, dependency upgrades, or refactors):
- Commit the current operational state.
- Push the current state to remote origin to ensure a recovery point.

### 4. Failure Handling
If a `git push` fails:
- Immediately preserve local commits (ensure the git log is saved).
- Generate an incident report documenting the error.
- Notify the user of the failure and maintain local state until resolution.

## Verification
- Remote repository matches local state (`git log -1`).
- Artifacts are visible in the appropriate directory structure on GitHub.

## Rollback / Recovery
- If an artifact update causes a regression, use `git checkout <commit_hash> <artifact_path>` to revert specific files or `git reset` for full state recovery.
