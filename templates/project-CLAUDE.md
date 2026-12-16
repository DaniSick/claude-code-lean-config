# [Project name]

<!-- Copy to your project root as CLAUDE.md. Write only what Claude could not find by reading the
     repo, and delete sections you do not need. Aim for well under 200 lines: this loads in every
     session. HTML comments like this one are stripped before loading.
     Procedures go in .claude/skills/. Rules for one area go in .claude/rules/ with `paths`. -->

## Commands

<!-- Only those that are not obvious from package.json, composer.json, or the Makefile.
     e.g. Tests run inside Sail: `./vendor/bin/sail test --filter=Name` -->

## Decisions

<!-- Choices the code does not explain, with the reason.
     e.g. Money is stored as integer cents because the payment provider rounds differently. -->

## Where the code misleads

<!-- e.g. `LegacyInvoice` looks unused, but the nightly export loads it by class name. -->

## Needs approval

<!-- e.g. Migrations on `payments`: production has 40M rows and cannot lock. -->
