# Local SEO Audit

An early-stage, dependency-free Python CLI for inspecting basic on-page SEO signals on small-business websites.

## Quick start

Requires Python 3.9+. No API keys or dependencies.

```sh
python3 audit.py https://example.com
python3 -m unittest -v
```

The tool returns JSON containing page title, description, heading count, image alt-attribute coverage, JSON-LD presence, link count and heuristic recommendations.

## Limitations

This is a single-page static HTML audit, not a ranking predictor. It does not render JavaScript, validate schema types, check broken links, measure Core Web Vitals, or verify Google Business Profile data. Phone detection is a US-format heuristic. Use only on sites you are authorized to inspect and respect site policies.

## Contributing

Issues and pull requests are welcome. Include a reproducible example and tests for changes. Never commit credentials or customer data.

## Roadmap

Schema validation, internal link health checks, accessibility checks and exportable reports.
