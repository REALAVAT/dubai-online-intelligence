# Repository layout and handoff notes

Two GitHub repositories are used for this project:

- **Private (main project):** https://github.com/REALAVAT/dubai-online-intelligence-private
  The source of truth. All development, full history, evidence, and any sensitive project data live here.
- **Public (temporary review copy):** https://github.com/REALAVAT/dubai-online-intelligence
  A temporary mirror used only so Ahmad's other AI agents can review progress without GitHub access. It must never contain secrets, credentials, VPS details, personal data, or other sensitive information. It will be removed or made private before the project finishes.

Workflow: commit and push to the private repository first, then mirror the non-sensitive content to the public repository.
