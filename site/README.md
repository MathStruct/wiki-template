# Build and publish

Run from the repository root with Git, Node 22, npm, Python 3.10+ and PyYAML. Use a disposable checkout for unfamiliar content. Building runs the site's configuration and the renderer's dependency installation.

```sh
python check.py
python -m unittest discover -s tests
site/build.sh
python site/verify.py
```

For local development run `site/build.sh --serve`. Open the URL printed by Quartz. The shared preset defaults to port 8080. Open the generated site through a web server so search and navigation can load their indexes.

## Isolation

The build uses its own ignored checkout of [MathStruct Quartz](https://github.com/MathStruct/quartz/blob/4e13764ec45f9193892f77a42f30f3bd2fbf90f1/MATHSTRUCT.md). The revision is pinned in build.sh. The preset supplies TikZ, tabs, math, theme and navigation. This project's layout adds a status label and shortcuts from available headings, with search local to this wiki. The article toolbar links to the Markdown on main using the original filename. Generated lists link to the wiki directory. At 1,200 CSS pixels and below, the explorer moves into the top menu and the right column disappears. No shared configuration, search registry, DNS or other site's deployment is changed.

The content root is wiki/. Templates and private folders are excluded. Draft status is visible to readers. Keep confidential drafts out of the public repository. Update the pin deliberately in a branch and inspect both diagram themes, code tabs and paths before merging.

## GitHub Pages

In the target repository select Settings → Pages → GitHub Actions once. Pull requests build and upload an artifact without deployment permissions. Pushes to main and manual runs on main deploy the verified artifact. The deployment uses the repository's github-pages environment. To roll back, revert the offending change and allow CI to deploy the restored revision.

For a new project change baseUrl, page title, footer and homepage links. Replace the Functor-specific assertions and arithmetic examples with checks for your own reference article. Verify the project subpath and canonical URLs. The workflow never publishes to the organization root.
