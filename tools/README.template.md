<p align="center">
  <img src="assets/sea-chart.jpg" alt="A hand-inked sea chart: every business function is an island sized by how many working workflows it holds, and the five GTM islands, Sales, Marketing, Customer Success, RevOps and Research, sit inside one red depth line" width="100%" />
</p>

# Atlas Workflow Sea

The workflow library of [GTM-Atlas](https://github.com/Swarno1996/GTM-Atlas). GTM-Atlas gives an AI the method and the rules for building GTM automation; the Sea holds the working workflows to build from, sorted by business function.

**{{total}} entries: {{n8n}} n8n workflows, {{langdock}} Langdock build specs, {{linked}} linked only.** Every stored n8n workflow imports into n8n 2.49.8 and passes the GTM-Atlas linter. Duplicates were removed; files that no longer run were left out.

## Find a workflow

{{table}}

Each workflow folder holds `workflow.json` (import it in n8n: Workflows, Import from file) and a README with what it does, a graph, the apps and credentials it needs, any linter warnings to fix first, and its credit. `index.json` and `index.csv` list everything in one place for search and for AI tools.

## What "checked" means

| Mark | Meaning |
|---|---|
| unit and e2e | built in GTM-Atlas; logic tested with fixtures, and the workflow run in a real n8n against mock APIs |
| unit and import | built in GTM-Atlas; logic tested with fixtures, imports into n8n 2.49.8; not run end to end |
| engine tested, e2e | calls gtm-prospecting-engine, whose code has its own tests; the workflow was run in a real n8n against the engine in mock mode |
| engine tested, import | calls gtm-prospecting-engine, whose code has its own tests; the workflow imports into n8n 2.49.8 |
| lint and import | passes the GTM-Atlas linter and imports into n8n 2.49.8; not run against live services |
| spec | a Langdock build spec: Langdock workflows are built in its editor |
| linked only | the source has no license, so the workflow is linked, not stored |

Nothing here was run with your accounts. Add your credentials, read the warnings in the README, and run it once with test data before you switch it on.

## Use it with an AI

1. Give your AI the [GTM-Atlas skill and repo](https://github.com/Swarno1996/GTM-Atlas) first: it carries the method and the rules.
2. Point it at this repo (or `index.json`). The skill searches here before it builds anything new, adapts the closest workflow, and lints the result.
3. Tell it about your organization first: the [GTM-Atlas method](https://github.com/Swarno1996/GTM-Atlas/blob/main/method/README.md) walks through it in ten short steps (business, CRM, processes, interviews, outcomes), so the workflow fits how you work and has a number to beat.

## Add a workflow

1. Run `python tools/validate_workflow.py your.json` and fix every error.
2. Import it into n8n once to be sure it loads.
3. Put it in `functions/<function>/<area>/<name>/` with `workflow.json`; remove credential ids and pinned data.
4. Rebuild the index: `python tools/build_sea.py --src <clones> --atlas <GTM-Atlas>` then `python tools/render_sea.py`, or add your row to `index.json` by hand and run `render_sea.py`.
5. Open a pull request. Say where the workflow came from and under which license.

## Credits and licenses

The tooling and the workflows from GTM-Atlas and gtm-prospecting-engine are MIT. Community workflows keep their own license, stated in each README: most come from the awesome-n8n-templates collection compiled by Enes Cingoz (CC BY 4.0), many of them first published by their authors in the n8n.io template library; two come from the n8n-workflows collection by Zie619 (MIT). Only credential ids, pinned data and instance ids were removed. See [NOTICE.md](NOTICE.md).
