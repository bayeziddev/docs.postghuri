// The theme has a search box but no search. This looks through every page's title and text.
const input = document.getElementById("search-input");
const results = document.getElementById("search-results");
const root = new URL("../../../", document.currentScript.src);
let pages;

async function search() {
  const words = input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
  pages ??= fetch(new URL("static/search.json", root)).then((r) => r.json());
  const all = await pages;
  const score = (page) => (words.every((w) => page.title.toLowerCase().includes(w)) ? 2 : words.every((w) => page.text.includes(w)) ? 1 : 0);
  const found = words.length ? all.map((page) => [score(page), page]).filter(([s]) => s).sort((a, b) => b[0] - a[0]).slice(0, 8) : [];
  results.replaceChildren(...found.map(([, page]) => Object.assign(document.createElement("a"), { href: new URL(page.path, root).href, textContent: page.title })));
  if (words.length && !found.length) results.textContent = "Nothing found.";
  results.classList.toggle("visible", words.length > 0);
}

input.addEventListener("input", search);
input.addEventListener("keydown", (e) => {
  if (e.key === "Enter") results.querySelector("a")?.click();
  if (e.key === "Escape") results.classList.remove("visible");
});
document.addEventListener("click", (e) => {
  if (!e.target.closest(".api-search")) results.classList.remove("visible");
});
