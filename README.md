# HAAL field notes

A visual library for AI and software engineering, with the **Do tank 2027** pathway: 38 French courses combining narration, synchronized diagrams, source notes and optional guided exercises.

## Build locally

Run `python3 build.py`, then `python3 -m unittest discover -s tests -v`. The output is `_site/`. No external Python dependency is required.

For a local HTTP preview, run `python3 -m http.server 8765 --bind 127.0.0.1 --directory _site`.

## Optional training pathway

An approved bundle in `content/training/` adds a **Formations** entry, a searchable
course list and an interactive prerequisite map. MP3 sequences stay separate from
HTML and play only when requested. An external draft can be checked with
`python3 build.py --training-preview /absolute/path/to/bundle`; it goes to the
private `_preview/` directory, which the deployment workflow never uploads.
See [publisher/TRAINING.md](publisher/TRAINING.md) for the schema, review gates,
media size checks and learner progress migration. No KiroCrew service is required.

## Source and maintenance

`content/catalogue.json` is the entry point and points to `content/training/catalogue.json` for the courses. The catalogues contain approved metadata, visuals, content, publication dates, technical review dates and revision notes. The build generates static HTML and `maintenance/ledger.json`, with a next action and due date for each article and course.

`publisher/EDITORIAL.md` contains the writing, source, visual, approval, and maintenance rules. `AGENTS.md` makes those rules visible to repository agents. Private research material stays outside this repository.

The `site` branch is the release source. GitHub Actions builds and deploys Pages on approved pushes and refreshes age labels daily. Pull requests build and check without deploying. Scheduled builds use no LLM. They cannot approve content or record a technical review.

## Publication proof

Creation and update are proven only by reading the corresponding public page after each deployment.

GitHub workflow setup follows [the official Pages workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages). Pages must use GitHub Actions as its publishing source.
