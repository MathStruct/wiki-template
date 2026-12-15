import { h } from "preact"
import { siteLayout } from "./mathstruct/layout"
import type { QuartzComponent } from "./quartz/components/types"

export const { sharedPageComponents, defaultContentPageLayout, defaultListPageLayout } =
  siteLayout({
    footerLinks: {
      "Edit on GitHub": "https://github.com/MathStruct/wiki-template",
      "Editorial guide": "https://github.com/MathStruct/wiki-template/blob/main/docs/Guide.md",
    },
    searchSites: [],
  })

// Runs only in this project. Reader status and anchors come from the note itself.
const ReadingGuide: QuartzComponent = ({ fileData }) => {
  const { kind, status } = fileData.frontmatter ?? {}
  if (!kind || !status) return null
  const routes = new Map([
    ["definition", "Definition"], ["examples", "Examples"], ["properties", "Properties"],
    ["statement", "Statement"], ["implementations", "Code"], ["sources", "Sources"],
  ])
  return h("nav", { class: "reading-guide", "aria-label": "Article shortcuts" },
    h("span", { class: String(status) }, String(kind) + " · " + String(status)),
    ...(fileData.toc ?? []).filter(({ slug }) => routes.has(slug))
      .map(({ slug }) => h("a", { href: "#" + slug }, routes.get(slug))),
  )
}
ReadingGuide.css = `
.reading-guide { display:flex; flex-wrap:wrap; gap:.45rem 1rem; align-items:center;
  font-size:.9rem; padding:.7rem 0; border-block:1px solid var(--lightgray); margin:1rem 0 }
.reading-guide span { text-transform:uppercase; font: .78rem var(--codeFont); letter-spacing:.05em }
.reading-guide .planned { color:var(--secondary); font-weight:bold }
`
defaultContentPageLayout.beforeBody.push(ReadingGuide)
