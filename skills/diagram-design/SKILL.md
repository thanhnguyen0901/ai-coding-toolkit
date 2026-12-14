---
name: diagram-design
description: Draw evidence-based Mermaid architecture, dependency and sequence diagrams across one or more repositories.
---

# Diagram design

Default to an inline Mermaid diagram in the user's language. Save only when asked. In local workspace mode keep files under the parent .ai/diagrams/ directory, outside child repositories. Skip existing files and symlinks.

1. Choose one question. Use flowchart TD for dependencies, sequenceDiagram for one runtime scenario, or erDiagram for verified schema relationships.
2. Start from .ai/repository-map.md if present. Follow relevant repository instructions. Inspect only the caller, contract and handler or schema needed for that question. Match methods and paths, event names or package identifiers. Repository names alone do not prove edges.
3. Prefer short aliases with quoted human labels. Use at most five participants per sequence and split larger views by flow. Use solid arrows for verified calls and dotted arrows for hypotheses in flowcharts. Omit unsupported sequence steps and list gaps separately.
4. Keep credentials, customer data, private hostnames and payload values out. Never upload source or diagrams to online renderers.
5. Provide a compact evidence list mapping each relationship to relative paths and symbols. Distinguish design proposals from observed behavior. Mention missing evidence.
6. Check IDs, arrows and participant order. If a trusted local Mermaid renderer is available, validate locally without installing packages. Report whether rendering was actually checked.
