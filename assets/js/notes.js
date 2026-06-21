document.addEventListener("DOMContentLoaded", async () => {
  const list = document.querySelector("#notes-list");
  const summary = document.querySelector("#notes-summary");
  const filters = [...document.querySelectorAll(".note-filter")];
  if (!list || !summary) return;
  try {
    const response = await fetch("./data.json");
    if (!response.ok) throw new Error("data unavailable");
    const data = await response.json();
    let mode = "featured";

    function createCard(note) {
      const article = document.createElement("article");
      article.className = "note-card";
      const meta = document.createElement("div");
      meta.className = "note-meta";
      const date = document.createElement("time");
      date.textContent = note.date;
      const label = document.createElement("span");
      label.textContent = note.featured ? "精选手记" : note.year;
      meta.append(date, label);
      const excerpt = document.createElement("blockquote");
      excerpt.className = "note-excerpt";
      excerpt.textContent = note.excerpt;
      const full = document.createElement("p");
      full.className = "note-full";
      full.textContent = note.body;
      const expand = document.createElement("button");
      expand.type = "button";
      expand.className = "note-expand";
      expand.textContent = "阅读全文";
      expand.addEventListener("click", () => {
        const open = article.classList.toggle("is-expanded");
        expand.textContent = open ? "收起全文" : "阅读全文";
      });
      article.append(meta, excerpt, full, expand);
      return article;
    }

    function render() {
      const entries = data.entries.filter((note) => {
        if (mode === "featured") return note.featured;
        if (mode === "all") return true;
        return note.year === mode;
      });
      list.replaceChildren();
      summary.textContent = mode === "featured"
        ? `从 ${data.entryCount} 篇记录中择出 ${data.featuredCount} 篇，按年份慢慢读。`
        : mode === "all"
          ? `正在呈现全部 ${data.entryCount} 篇手记。每一篇都是一次当下的记录。`
          : `${mode} 年，共 ${entries.length} 篇手记。`;
      if (!entries.length) {
        const empty = document.createElement("p");
        empty.className = "note-empty";
        empty.textContent = "这一年的手记仍在整理中。";
        list.append(empty);
        return;
      }
      entries.forEach((note) => list.append(createCard(note)));
    }

    filters.forEach((filter) => filter.addEventListener("click", () => {
      mode = filter.dataset.filter;
      filters.forEach((item) => item.classList.toggle("is-active", item === filter));
      render();
    }));
    render();
  } catch (error) {
    list.textContent = "手记数据暂时无法读取，请稍后再试。";
  }
});
