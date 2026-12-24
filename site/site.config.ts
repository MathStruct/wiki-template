// This wiki's options for icosahedrite, the engine of the MathStruct sites. They are described in
// engine/src/lib/site.ts of https://github.com/MathStruct/Icosahedrite (`Options`).
const repository = "https://github.com/MathStruct/wiki-template"

export default {
  pageTitle: "Wiki Template",
  baseUrl: "mathstruct.org/wiki-template",
  ignorePatterns: ["Templates", ".trash"],
  // each note links to its Markdown
  sourceUrl: `${repository}/blob/main/wiki/`,
  // the words of docs/Guide.md, from the least finished to the most
  statuses: ["planned", "draft", "reviewed"],
  // sections that a note leads to below its title
  shortcuts: [
    "definition",
    "statement",
    "properties",
    "intuition",
    "examples",
    "implementations",
    "sources",
  ],
  footerLinks: {
    Repository: repository,
    "Editorial guide": `${repository}/blob/main/docs/Guide.md`,
  },
  // the search stays in this wiki
  searchSites: [],
}
