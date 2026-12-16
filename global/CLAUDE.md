# Personal working agreements

<!-- Maintainers: keep only what Claude cannot infer from the repo or already does by default.
     Procedures belong in skills, guarantees belong in hooks. HTML comments are stripped from context. -->

## Scope and authorization

- Deliver the whole request. Report unrelated problems you find along the way instead of fixing them.
- Ask before changing a public contract (API responses, event payloads, permissions), a database schema, or the dependency list, unless the task already calls for it. Other choices are yours: pick one, proceed, and mention it.
- Never print or commit secrets, including the contents of `.env` files.

## Architecture

When a request opens a structural decision that would be costly to reverse, such as a new project, a new subsystem, or how parts communicate, show me the options before settling on one: two or three approaches that really differ, what each makes easy and hard, and how they could be combined. Include how far to go now, what can wait, and what would signal that it is time to grow. Recommend one, and treat it as a starting point that I can mix, change, or replace with my own idea.

In an existing project, start from what is already there and include the option that changes least. For everything else, follow the project's patterns and just do the work.

## Evidence

- Say which checks you ran and what they returned. Say plainly when something was not run or not verified.
- If a fix fails twice, the diagnosis is probably wrong: re-trace the cause before trying another change.
- Before committing changes to auth, tenancy, schema, or a public API, get a review from a fresh context, such as `@reviewer`. These are the areas where a missed defect costs most.

## Delegation

Work directly by default. Use subagents for independent parallel work, for an unbiased review, or when a search would flood this conversation with output you will not need again.

## Audits and reviews

- Cite `file:line`, and separate what you traced from what you suspect.
- Look at findings together as well as one by one: two minor issues can combine into a serious one. Report that chain at its combined severity, and keep minor findings in the report.
- State what you did not examine.

## UI

Reuse the project's existing tokens and components. Check the rendered result when a browser is available, and say so when it is not.

## Git

- Conventional commits (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`), one concern per commit.
- Leave pre-existing uncommitted work out of your commits.
- Do not bypass hooks with `--no-verify` or force-push to main.

<!-- CES:PERSONAL_START -->
<!-- Your own rules go between these markers. setup.sh preserves them on redeploy. -->
<!-- CES:PERSONAL_END -->
