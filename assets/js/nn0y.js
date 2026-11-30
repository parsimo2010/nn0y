(() => {
  const menu = document.querySelector(".nn-menu");
  const menuToggle = menu.querySelector("summary");
  const searchToggle = document.querySelector(".nn-search-toggle");
  const search = document.querySelector("#site-search");
  const content = document.querySelector(".initial-content");

  function setSearch(open) {
    menu.open = false;
    content.classList.toggle("is--hidden", open);
    search.classList.toggle("is--visible", open);
    searchToggle.setAttribute("aria-expanded", String(open));
    if (open) search.querySelector("input")?.focus();
    else searchToggle.focus();
  }

  if (searchToggle && search) {
    searchToggle.hidden = false;
    searchToggle.setAttribute("aria-controls", search.id);
    searchToggle.addEventListener("click", () => setSearch(!search.classList.contains("is--visible")));
  }

  document.addEventListener("click", (event) => {
    if (!menu.contains(event.target)) menu.open = false;
  });
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    if (menu.open) {
      menu.open = false;
      menuToggle.focus();
    } else if (search?.classList.contains("is--visible")) {
      setSearch(false);
    }
  });

  // Give keyboard users access to horizontal scrolling when content needs it.
  if ("ResizeObserver" in window) {
    const observer = new ResizeObserver((entries) => {
      for (const { target } of entries) {
        if (target.scrollWidth > target.clientWidth + 1) target.tabIndex = 0;
        else target.removeAttribute("tabindex");
      }
    });
    for (const table of document.querySelectorAll(".page__content table")) {
      const region = document.createElement("div");
      region.setAttribute("role", "region");
      region.setAttribute("aria-label", "Scrollable table");
      region.className = "nn-scroll-table";
      table.before(region);
      region.append(table);
      observer.observe(region);
    }
    for (const pre of document.querySelectorAll(".page__content pre")) {
      pre.setAttribute("aria-label", "Code block");
      observer.observe(pre);
    }
  }
})();
