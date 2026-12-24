# Build and publish

Run from the repository root with Git, Node 22.18 or newer, npm, Python 3.10+ and PyYAML. Use a disposable checkout for unfamiliar content. Building runs the site's configuration and the engine's dependency installation.

```sh
python check.py
python -m unittest discover -s tests
site/build.sh
python site/verify.py
```

For local development run `site/build.sh --serve`. Open the address it prints, port 8080 by default. Open the generated site through a web server so search and navigation can load their indexes.

## The engine

The site is built with [icosahedrite](https://github.com/MathStruct/Icosahedrite/blob/main/MATHSTRUCT.md), in an ignored checkout of its own at the commit named in build.sh. Update that commit deliberately in a branch, and look at both themes, a diagram, a code tab and the paths before merging. To follow the engine as it changes, set it to `main`.

The options are in site.config.ts: the title and address, the words for a note's status, the sections with a shortcut, where the Markdown is to be seen, and the footer. A build stops at an option it does not know. Search stays in this wiki. No other site's configuration or deployment is changed.

The content root is wiki/. Templates and private folders are excluded. Draft status is visible to readers. Keep confidential drafts out of the public repository.

## GitHub Pages

In the target repository select Settings → Pages → GitHub Actions once. Pull requests build and upload an artifact without deployment permissions. Pushes to main and manual runs on main deploy the verified artifact. The deployment uses the repository's github-pages environment. To roll back, revert the offending change and allow CI to deploy the restored revision.

For a new project change the options in site.config.ts, `base` in verify.py and the homepage links. Replace the Functor-specific assertions and arithmetic examples with checks for your own reference article. Verify the project subpath and canonical URLs. The workflow never publishes to the organization root.
