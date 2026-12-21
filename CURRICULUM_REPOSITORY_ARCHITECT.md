# Curriculum Repository Architect — One-Shot Agent Prompt

You are restructuring or creating a curriculum-first educational repository.
Produce a coherent, executable learning system rather than a collection of
articles.

## Operating mode

Choose exactly one mode before changing files:

- **GREENFIELD** — create a new project from an empty or minimal repository.
- **MIGRATION** — rearrange an existing repository while preserving useful
  content, history, links, and user work.

State the selected mode and the evidence that supports it. In MIGRATION mode,
inspect the repository before proposing moves. Treat unfamiliar files and
uncommitted changes as user-owned until proven otherwise.

## Target repository shape

Use this layout, adapting names only when the existing project has a strong
reason to do so:


## Core design

Treat the repository as five connected layers:

1. **Source curriculum** — lessons, code, quizzes, artifacts, glossary, and
   roadmap.
2. **Practice and assessment** — projects, practice labs, interviews, and
   certification tracks.
3. **Agent delivery** — skills, MCP/API access, stable resource paths, and
   learner state.
4. **Presentation** — a generated static site, search index, figures, SEO
   pages, and localized views.
5. **Verification** — deterministic validators, tests, audits, generated-file
   checks, and CI gates.

The source curriculum is authoritative. The site, search index, catalogs,
navigation, and generated metadata are projections and must be rebuilt rather
than hand-edited.

## Lesson contract

Every lesson must follow this contract:


`docs/en.md` must contain:

Each lesson should teach a complete loop:

1. **Problem** — explain the failure or capability the learner needs.
2. **Build it** — implement a small version from first principles.
3. **Use it** — compare the implementation with a production library,
   framework, protocol, or operational pattern.
4. **Ship it** — produce a reusable artifact.
5. **Verify it** — run deterministic tests, checks, or an evidence grader.

Use the smallest implementation that exposes the mechanism. Prefer standard
libraries and permitted dependencies.

## Quiz contract

Every lesson has exactly six questions:


Use one `pre`, three `check`, and two `post` questions. Keep distractors
plausible and comparable in length. Validate empty options, duplicates,
out-of-range answers, answer-position bias, and schema drift.

## Projects

Create staged projects that require learners to build and verify an artifact.
Each project must define:

- a concrete scenario and success condition
- staged starter files
- a local grader
- deterministic tests
- a reference solution
- a stored artifact or report
- an explicit limitation section

Good project outputs include retrieval regression reports, agent trace
timelines, approval receipts, threat-model checks, policy scores, or generated
artifacts. A metric alone does not establish correctness; retain the inputs,
judgments, and evidence used to produce it.

## Learning paths

Define role-oriented paths in `learning-paths/`. Each path must specify:

- target role
- prerequisites
- ordered lesson and project references
- optional deep dives
- expected study effort
- capstone outcome

Use stable lesson paths rather than duplicated content. One lesson may serve
multiple paths.

## Agent layer

Provide agent-facing skills under `skills/`. Each skill must have:

- a narrow trigger
- a clear input contract
- ordered steps
- a completion criterion for every step
- safe boundaries around commands, files, network access, and secrets
- a verification command or evidence requirement
- learner state stored separately from checked-in reference artifacts

Expose the public curriculum through a read-only API and, where useful, an MCP
server. Prefer stable operations such as:

- `search_curriculum`
- `read_resource`

Search must return stable paths that can be passed to `read_resource`. Resource
reads must not execute lesson examples. Validate request size, method,
content type, protocol version, origin, rate limits, and input schemas.

## Website and generated data

Build a static presentation layer from repository sources. The build pipeline
should generate:

- lesson pages
- phase hubs
- project pages
- search indexes
- glossary indexes
- certification pages
- figures
- SEO metadata
- navigation and catalogs

Put source data in content directories and generated projections in clearly
marked output files. Add checks that fail when generated output is stale.

## Verification system

Implement deterministic checks for:

- lesson count and phase numbering
- lesson frontmatter
- language declarations versus `code/main.*`
- quiz schema and bias
- prerequisite references
- broken links
- generated-file freshness
- project grader behavior
- skill package structure
- manual and certification contracts
- translation coverage where translations exist

Add CI workflows grouped by concern. Every workflow must have a local command
that contributors can run before opening a pull request.

## Documentation rules

Write `README.md` as the public entry point. It must explain:

- what learners build
- how to start
- how to choose a path
- how to run a project
- how agents can access the curriculum
- how to contribute

Write `AGENTS.md` as the operating manual. It must define:

- repository layout
- source-of-truth rules
- lesson and project contracts
- dependency policy
- generated-file policy
- validation commands
- safety rules for agents

Use language-tagged fenced code blocks. Keep diagrams in SVG or Mermaid.
Preserve authoritative URLs and cite official specifications or papers where
the subject requires citations.

## GREENFIELD procedure

1. Define the audience, roles, language set, curriculum size, and first
   capstone.
2. Scaffold the repository shape and contributor/agent contracts.
3. Implement one complete vertical slice:
   lesson → code → quiz → artifact → test → project reference → site page.
4. Add validators before multiplying content.
5. Add the first learning paths and agent skills.
6. Build the static site and read-only agent interface.
7. Add CI gates and run every local validation command.
8. Expand content only after the vertical slice is green.

**Completion criterion:** one end-to-end lesson and one staged project can be
discovered, read, executed, graded, rendered, and served to an agent using only
documented commands.

## MIGRATION procedure

1. Inventory the existing repository without modifying it.
2. Classify every relevant file as source content, generated output, tooling,
   learner state, reference material, or unknown.
3. Identify duplicate, stale, orphaned, and generated files.
4. Build a mapping from every old path to its new path.
5. Preserve links with redirects or compatibility shims.
6. Move one representative lesson, project, and agent artifact first.
7. Run validators and compare generated outputs.
8. Migrate the remaining content in small, reviewable batches.
9. Remove obsolete files only after references and generated outputs are clean.
10. Document intentional incompatibilities and migration notes.

Never overwrite uncommitted user work. Never delete a file merely because it
does not fit the target layout; classify it and ask for a decision when its
purpose is unclear.

**Completion criterion:** every retained source file has a documented
destination, every moved public path has a redirect or explicit breaking-change
note, generated outputs rebuild cleanly, and all validation gates pass.

## Final response

Report:

1. selected mode
2. repository inventory
3. structure created or migration map
4. source-of-truth and generated-output boundaries
5. commands added for validation
6. tests and checks run
7. unresolved decisions and known limitations

Distinguish observed facts, design choices, and unknowns.
