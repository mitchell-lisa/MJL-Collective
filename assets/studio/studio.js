// Manual project browsing. The site captures and destination change together.
(() => {
  "use strict";
  const stage = document.querySelector(".window");
  if (stage) {
    const pages = [...stage.querySelectorAll(".display-surface a")];
    const controls = [...stage.querySelectorAll("button[data-step]")];
    const visit = stage.querySelector(".project-link");
    const status = stage.querySelector("[data-status]");
    let current = 0;
    let touch;
    const prepare = index => {
      const img = pages[index].querySelector("img");
      if (!img.hasAttribute("src")) img.src = img.dataset.src;
    };
    const modulo = n => (n + pages.length) % pages.length;
    function step(direction) {
      current = modulo(current + direction);
      prepare(current);
      const page = pages[current];
      pages.forEach(p => { p.hidden = p !== page; });
      visit.href = page.href;
      for (const key of ["target", "rel"]) {
        if (page.hasAttribute(key)) visit.setAttribute(key, page.getAttribute(key));
        else visit.removeAttribute(key);
      }
      const external = page.target === "_blank";
      visit.textContent = external ? "Visit Website" : "View Project";
      visit.setAttribute("aria-label", visit.textContent + " for " + page.dataset.name);
      status.textContent = page.dataset.name + ", " + (current + 1) + " of " + pages.length;
      prepare(modulo(current + direction));
    }
    controls.forEach(b => {
      b.hidden = pages.length < 2;
      b.addEventListener("click", () => step(Number(b.dataset.step)));
    });
    stage.addEventListener("keydown", e => {
      if (!["ArrowLeft","ArrowRight"].includes(e.key)) return;
      e.preventDefault();
      const wasScreen = e.target.closest(".display-surface");
      step(e.key === "ArrowRight" ? 1 : -1);
      if (wasScreen) pages[current].focus({ preventScroll:true });
    });
    stage.addEventListener("touchstart", e => {
      touch = e.touches.length === 1 ? e.touches[0] : null;
    }, {passive:true});
    stage.addEventListener("touchend", e => {
      if (!touch) return;
      const x = e.changedTouches[0].clientX - touch.clientX;
      const y = e.changedTouches[0].clientY - touch.clientY;
      if (Math.abs(x) > 48 && Math.abs(x) > Math.abs(y) * 1.6) step(x < 0 ? 1 : -1);
      touch = null;
    }, {passive:true});
    window.addEventListener("load", () => {
      if (!navigator.connection?.saveData) {
        prepare(modulo(1));
        prepare(modulo(-1));
      }
    }, { once:true });
  }
  const archive = document.querySelector(".archive");
  if (archive) {
    const select = archive.querySelector("select");
    const button = archive.querySelector("[data-layout]");
    const grid = archive.querySelector(".portfolio-grid");
    const count = archive.querySelector("[data-count]");
    const rows = [...grid.querySelectorAll("[data-project]")];
    function refresh() {
      rows.forEach(row => {row.hidden = select.value !== "All" && row.dataset.category !== select.value;});
      const n = rows.filter(row => !row.hidden).length;
      count.textContent = n === 1 ? "One project" : n + " projects";
    }
    button.addEventListener("click", () => {
      const list = grid.classList.toggle("as-list");
      button.textContent = list ? "Grid view" : "List view";
    });
    select.addEventListener("change", refresh);
    window.addEventListener("pageshow", refresh);
    archive.querySelector(".options").hidden = false;
  }
  const menu = document.querySelector("#mobile-menu");
  const button = document.querySelector(".open-menu");
  if (menu && button && menu.showModal) {
    button.hidden = false;
    button.addEventListener("click", () => {
      menu.showModal();
      button.setAttribute("aria-expanded","true");
    });
    menu.querySelector("[data-close]").addEventListener("click", () => menu.close());
    menu.addEventListener("close", () => button.setAttribute("aria-expanded","false"));
    menu.addEventListener("click", e => { if (e.target.closest("a")) menu.close(); });
    window.addEventListener("pageshow", () => { if (menu.open) menu.close(); });
    matchMedia("(min-width: 701px)").addEventListener("change", e => {
      if (e.matches && menu.open) menu.close();
    });
  }
})();
