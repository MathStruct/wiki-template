import { h } from "preact"
import { siteLayout } from "./mathstruct/layout"
import type { QuartzComponent } from "./quartz/components/types"

export const { sharedPageComponents, defaultContentPageLayout, defaultListPageLayout } =
  siteLayout({
    footerLinks: {
      "Repository": "https://github.com/MathStruct/wiki-template",
      "Editorial guide": "https://github.com/MathStruct/wiki-template/blob/main/docs/Guide.md",
    },
    searchSites: [],
  })

// Runs only in this project. Reader status and anchors come from the note itself.
const ReadingGuide: QuartzComponent = ({ fileData }) => {
  const { kind, status } = fileData.frontmatter ?? {}
  const path = fileData.relativePath?.split("/").map(encodeURIComponent).join("/")
  const source = path
    ? "https://github.com/MathStruct/wiki-template/blob/main/wiki/" + path
    : "https://github.com/MathStruct/wiki-template/tree/main/wiki"
  const routes = new Map([
    ["definition", "Definition"], ["intuition", "Intuition"], ["examples", "Examples"], ["properties", "Properties"],
    ["statement", "Statement"], ["implementations", "Code"], ["sources", "Sources"],
  ])
  return h("nav", { class: "reading-guide", "aria-label": "Article shortcuts" },
    kind && status && h("span", { class: String(status) }, String(kind) + " · " + String(status)),
    ...(fileData.toc ?? []).filter(({ slug }) => routes.has(slug))
      .map(({ slug }) => h("a", { href: "#" + slug }, routes.get(slug))),
    h("a", { class: "note-source", href: source }, path ? "Source on GitHub" : "Wiki files on GitHub"),
  )
}
ReadingGuide.css = `
.reading-guide { display:flex; flex-wrap:wrap; gap:.45rem 1rem; align-items:center;
  font-size:.9rem; padding:.7rem 0; border-block:1px solid var(--lightgray); margin:1rem 0 }
.reading-guide span { text-transform:uppercase; font: .78rem var(--codeFont); letter-spacing:.05em }
.reading-guide .planned { color:var(--secondary); font-weight:bold }
.reading-guide .note-source { margin-inline-start:auto; white-space:nowrap }
@media (max-width:1200px) {
  #quartz-root > #quartz-body {
    grid-template-columns:minmax(0,1fr);
    grid-template-areas:"grid-sidebar-left" "grid-center" "grid-footer";
    grid-template-rows:auto auto auto;
    padding:0 clamp(1rem, 3vw, 2rem);
  }
  #quartz-root > #quartz-body .sidebar.right { display:none }
  #quartz-root > #quartz-body .center { grid-area:grid-center; min-width:0; width:100% }
  #quartz-root > #quartz-body .page-header { margin-top:0 }
  #quartz-root > #quartz-body .sidebar.left {
    height:auto; opacity:1; flex-direction:row; align-items:center; gap:.65rem;
    padding:.75rem 0; background:var(--light);
  }
  #quartz-root > #quartz-body .sidebar.left .readermode { display:none }
  #quartz-root > #quartz-body .sidebar.left .page-title { min-width:0 }
  .center article { overflow-wrap:anywhere }
  .center article .katex-display { overflow-x:auto; overflow-y:hidden }
}
@media (max-width:800px) {
  #quartz-root .explorer .explorer-content { width:100%; max-width:100% }
}
@media (800px < width <= 1200px) {
  #quartz-root > #quartz-body .sidebar.left .flex-component { margin-left:auto }
  #quartz-root .explorer, #quartz-root .explorer.collapsed { order:-1; flex:0 0 34px }
  #quartz-root .explorer button.desktop-explorer { display:none }
  #quartz-root .explorer button.mobile-explorer { display:flex; padding:5px; color:var(--dark) }
  #quartz-root .explorer .explorer-content {
    position:absolute; top:100%; left:0; width:20rem; background:var(--light);
    padding:1rem; max-height:70dvh; overflow:auto;
    border:1px solid var(--lightgray); border-radius:8px;
  }
  #quartz-root .explorer.collapsed .explorer-content, .hide-until-loaded ~ .explorer-content { display:none }
}
`
// Quartz chooses the initial explorer state on navigation. Also handle a live resize.
ReadingGuide.afterDOMLoaded = `
const narrowWiki = matchMedia("(max-width:1200px)")
narrowWiki.addEventListener("change", ({ matches }) => {
  const explorer = document.querySelector(".sidebar.left .explorer")
  explorer?.classList.toggle("collapsed", matches)
  explorer?.setAttribute("aria-expanded", String(!matches))
  document.documentElement.classList.remove("mobile-no-scroll")
})
`
defaultListPageLayout.beforeBody.push(ReadingGuide)
defaultContentPageLayout.beforeBody.push(ReadingGuide)
