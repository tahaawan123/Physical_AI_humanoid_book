# ADR-001: Technology Stack for Physical AI Book

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2025-12-22
- **Feature:** 001-physical-ai-book
- **Context:** Need to create a scalable, maintainable technical book on Physical AI and Humanoid Robotics that follows scientific accuracy principles, has proper citation support, and maintains readability standards for technical content.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

- Framework: Docusaurus v3+ (static site generator optimized for documentation)
- Content Format: Markdown/MDX (Markdown with JSX support for rich content)
- Primary Runtime: Node.js v20+ (for build tooling and development)
- Package Manager: npm/pnpm (for dependency management)
- Version Control: Git (for content versioning and collaboration)
- Content Structure: Modular organization with 5 modules and multiple chapters each
- Citation Format: APA format for academic rigor
- Readability Target: Flesch-Kincaid Grade 10-12 for accessibility

## Consequences

### Positive

- Docusaurus provides excellent search, versioning, and documentation-specific features out of the box
- MDX format allows rich content including diagrams, code blocks, and interactive elements
- Static site generation provides fast loading times and good SEO
- Git-based workflow enables collaborative authoring and content review
- Modular structure supports independent development and testing of content sections
- Built-in support for internationalization and accessibility features
- Strong community and plugin ecosystem for documentation needs

### Negative

- Lock-in to Docusaurus-specific features and ecosystem
- Additional complexity compared to simple static HTML
- Requires Node.js runtime for development and build processes
- Learning curve for team members unfamiliar with React/MDX
- Potential performance issues with very large documentation sets
- Dependency on npm ecosystem and potential supply chain risks

## Alternatives Considered

Alternative Stack A: GitBook + Markdown - Simpler but less flexible for technical content with code examples and diagrams. Lacks advanced customization options and may not support complex academic citations effectively.

Alternative Stack B: Sphinx + reStructuredText - More traditional for technical documentation but steeper learning curve and less modern development experience. Would require Python expertise instead of JavaScript/React skills.

Alternative Stack C: Hugo + Markdown - Static site generator with fast builds but less documentation-specific tooling and potentially more complex templating for academic citations and references.

## References

- Feature Spec: specs/001-physical-ai-book/spec.md
- Implementation Plan: specs/001-physical-ai-book/plan.md
- Related ADRs: None
- Evaluator Evidence: PHR documenting implementation decision in history/prompts/001-physical-ai-book/