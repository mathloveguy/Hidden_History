// Run with node --test scripts/test_reader_search.cjs. No browser or packages required.
const assert = require("node:assert/strict");
const {readFileSync} = require("node:fs");
const {join} = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

// The offline page loads classic scripts directly from the filesystem.
const search = vm.createContext({
  document: {
    createDocumentFragment() {
      return {
        childNodes: [],
        append(...nodes) {
          this.childNodes.push(...nodes);
        },
      };
    },
    createElement(tag) {
      return {tagName: tag.toUpperCase(), textContent: ""};
    },
    createTextNode(text) {
      return String(text);
    },
  },
});
vm.runInContext(readFileSync(join(__dirname, "../reader/search.js"), "utf8"), search);

const renderMarked = frag =>
  frag.childNodes
    .map(n => (typeof n === "string" ? n : `<${n.tagName.toLowerCase()}>${n.textContent}</${n.tagName.toLowerCase()}>`))
    .join("");

test("fold Latin accents and typographic variants without dropping vowel signs", () => {
  assert.equal(search.fold("L’ÉTÉ"), "lete");
  assert.equal(search.fold("선조실록".normalize("NFD")), "선조실록");
  assert.notEqual(search.fold("किताब"), search.fold("कतब"));
  assert.notEqual(search.fold("కా"), search.fold("క"));
  assert.equal(search.fold("κόσμος"), search.fold("ΚΌΣΜΟΣ"));
});

test("require all terms within one study and rank more complete passages first", () => {
  const entries = ["Havana", "Cuba", "Havana, Cuba"].map(text => ({folded:search.fold(text)}));
  const find = query => Array.from(search.searchEntries(entries, search.searchTerms(query)));
  assert.deepEqual(find(" Havana  Cuba HAVANA "), [entries[2], entries[0], entries[1]]);
  assert.deepEqual(find("Havana London"), []);
  assert.deepEqual(find("  ’ "), []);
});

test("markedText highlights grapheme-safe folded matches and clips long passages", () => {
  const accented = renderMarked(search.markedText("L’été à Paris", search.searchTerms("ete")));
  assert.equal(accented, "L’<mark>été</mark> à Paris");

  const hangul = renderMarked(search.markedText("선조실록".normalize("NFD") + " 기록", search.searchTerms("선조실록")));
  assert.ok(hangul.startsWith("<mark>"));
  assert.ok(hangul.endsWith("</mark> 기록"));

  const longPrefix = "word ".repeat(35);
  const clipped = renderMarked(search.markedText(longPrefix + "Havana archive" + " end".repeat(30), search.searchTerms("havana"), true));
  assert.ok(clipped.startsWith("…"));
  assert.ok(clipped.includes("<mark>Havana</mark>"));
});
