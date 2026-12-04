# Narrated courses on the existing Pages site

The site can serve static course readers, diagrams, transcripts and MP3 files.
It needs no KiroCrew gateway, login service or change to a local KiroCrew instance.
Playback is optional and starts only after a learner's action.

## Prepare and review

Keep the research export and voice-generation cache outside this public repository.
Prepare a selected bundle with `catalogue.json` and the explicitly listed files.
Use separate MP3 files for each sequence rather than base64 audio in HTML. Do not
duplicate the same audio as both a full-course file and sequence files. The reader
loads a sequence when it is opened; other courses are not downloaded in advance.

Preview an external bundle with:

```sh
python3 build.py --training-preview /absolute/path/to/selected-training-bundle
python3 -m http.server 8788 --bind 127.0.0.1 --directory _preview
```

This writes `_preview/`, displays the existing private-preview banner and adds the
training entry to its home page. `_preview/` is ignored and the Pages workflow
uploads only `_site/`. A default build does not use this external bundle.

Before public release, each course needs technical, rights/privacy and publication
approval. Narration also needs approval covering the voice reference and generated
media. Permission to listen to a reference is not automatically permission to use
that voice in a public course. Preserve the private version while this is resolved.
Read `EDITORIAL.md`; source URLs, dates and the scope of reported measurements stay
with the text. Remove private source exports and re-express their useful content
with public references. Do not treat removing a private link as an accuracy review.

## Bundle schema

`schema` is `1`. `lessons` lists `number`, `title`, `objective`, `revision`,
`source_date` (the evidence date, not the export date), `reader`, `transcript`,
`seconds`, `prerequisites`, `has_audio`, and `reviews`. Every referenced file must
appear in `files`, a mapping of bundle-relative path to SHA-256. Paths cannot escape
the bundle or use symlinks. Courses use `courses/101/index.html` style paths;
sequence media can live at `courses/101/audio/01.mp3`.

For public output, reviews `technical`, `rights_privacy` and `publication` must each
have `status: approved` and a real `date`. If `has_audio` is true, `narration` must
also be approved. The loader checks individual files, not only manifest metadata.
These recorded approvals do not replace the human reviews required by the policy.

Once approved, put the bundle in `content/training/`. The default build then adds
the home entry, navigation, searchable course list and dependency map. A missing
bundle leaves the current site unchanged. A draft bundle makes the public build
fail; it is never silently treated as published content.

## Size, portability and learner state

Use project-relative links: Pages may serve this repository below `/field-notes/`.
The build refuses over 950 MB of training files and over 1 GB of site output.
GitHub Pages also has a soft bandwidth limit, so inspect real monthly traffic
before offering many large media downloads. Git LFS is not a Pages media server.
No new hosting service is selected by this change.

Check desktop/mobile, both themes, playback at 1×, seek and visual cues, next
sequence, Markdown download, notes export/import, and the prerequisite route. Notes
remain in each learner's browser; changing origin does not migrate them. Keep the
old private courses and use the reader's progress export/import to transfer them.

After article-level publication approval, release on the named `site` branch and
verify the Actions deployment and the actual public URL. A local preview or a
successful push is not publication evidence.

Sources, consulted 4 December 2026:

- [What is GitHub Pages?](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)
- [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
- [Using custom workflows with Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
