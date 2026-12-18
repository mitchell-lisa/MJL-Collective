// The page links, service details and film URL work without the dialog enhancements.
(() => {
  "use strict";
  const one = (selector, root = document) => root.querySelector(selector);
  const all = (selector, root = document) => Array.from(root.querySelectorAll(selector));
  const primaryClick = e => !e.defaultPrevented && e.button === 0 &&
    !(e.altKey || e.metaKey || e.ctrlKey || e.shiftKey);

  function archive(root) {
    const links = all("[data-project]", root);
    const filters = all("[data-filter]", root);
    const target = one(".current-preview", root);
    const counter = one("[aria-live]", root);
    let current;
    function show(link) {
      if (!link || current === link) return;
      current = link;
      target.replaceChildren(one("template", link).content.cloneNode(true));
      for (const attr of ["href", "target", "rel"]) {
        if (link.hasAttribute(attr)) target.setAttribute(attr, link.getAttribute(attr));
        else target.removeAttribute(attr);
      }
      target.setAttribute("aria-label", one(".index-name", link).firstChild.textContent);
    }
    links.forEach(link => {
      link.addEventListener("pointerenter", e => { if (e.pointerType !== "touch") show(link); });
      link.addEventListener("focus", () => show(link));
    });
    filters.forEach(button => button.addEventListener("click", () => {
      const category = button.dataset.filter;
      filters.forEach(f => f.setAttribute("aria-pressed", f === button));
      links.forEach(link => { link.hidden = category !== "All" && link.dataset.category !== category; });
      const results = links.filter(link => !link.hidden);
      counter.textContent = results.length === 1 ? "1 project" : results.length + " projects";
      show(results[0]);
    }));
    one(".filters", root).hidden = false;
    show(links[0]);
  }

  function film(poster) {
    const cinema = one(".cinema");
    const video = one("video", cinema);
    const fallback = one(".film-fallback", cinema);
    const motion = matchMedia("(hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference)");
    poster.addEventListener("pointermove", e => {
      if (!motion.matches) return;
      const b = poster.getBoundingClientRect();
      poster.style.setProperty("--mx", ((e.clientX - b.left) / b.width - .5) * 46 + "px");
      poster.style.setProperty("--my", ((e.clientY - b.top) / b.height - .5) * 36 + "px");
    });
    poster.addEventListener("click", async e => {
      if (!primaryClick(e)) return;
      e.preventDefault();
      cinema.showModal();
      fallback.hidden = true;
      video.currentTime = 0;
      try { await video.play(); }
      catch (error) {
        // A blocked autoplay request still leaves the native play control available.
        if (error.name !== "NotAllowedError" && error.name !== "AbortError") fallback.hidden = false;
      }
    });
    video.addEventListener("error", () => { fallback.hidden = false; });
    cinema.addEventListener("close", () => video.pause());
  }

  function inquiry(panel) {
    const form = one("form", panel);
    const tabs = all("[data-kind]", panel);
    const success = one(".success", panel);
    const error = one(".form-error", panel);
    const submit = one("[type=submit]", form);
    const copy = one(".preview-copy", panel);
    const division = form.elements.division;
    const page = location.pathname.split("/")[1].replace(/\.html$/, "");
    if (page && Array.from(division.options).some(option => option.value === page)) division.value = page;
    let preview = false;
    const buttonTitle = () => preview ? "Request my preview" : "Send message";
    function select(kind) {
      if (submit.disabled) return;
      preview = kind === "preview";
      tabs.forEach(t => t.setAttribute("aria-pressed", t.dataset.kind === kind));
      all("[data-field]", form).forEach(label => {
        label.hidden = label.dataset.field !== kind;
        one("input, select, textarea", label).disabled = label.hidden;
      });
      copy.hidden = !preview;
      form.hidden = false;
      success.hidden = true;
      error.hidden = true;
      submit.textContent = buttonTitle();
    }
    tabs.forEach(tab => tab.addEventListener("click", () => select(tab.dataset.kind)));
    all("[data-inquiry]").forEach(link => link.addEventListener("click", e => {
      if (!primaryClick(e)) return;
      e.preventDefault();
      select(link.dataset.inquiry);
      panel.showModal();
      panel.scrollTop = 0;
    }));
    form.addEventListener("submit", async e => {
      e.preventDefault();
      if (submit.disabled || !form.reportValidity()) return;
      const data = Object.fromEntries(new FormData(form));
      if (preview) data.kind = "preview";
      error.hidden = true;
      submit.disabled = true;
      tabs.forEach(tab => { tab.disabled = true; });
      submit.textContent = "Sending…";
      try {
        const result = await fetch(form.action, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(data),
          signal: AbortSignal.timeout?.(30000)
        });
        if (!result.ok || !(await result.json()).ok) throw new Error("Unconfirmed");
        form.reset();
        form.hidden = true;
        success.hidden = false;
        copy.hidden = true;
        one("p", success).textContent = preview
          ? "Thank you. We’ll send your preview by email within a day."
          : "Thank you. Your message reached the studio. We’ll be in touch by email.";
        if (panel.open) one("button", success).focus();
      } catch {
        error.hidden = false;
        if (panel.open) error.scrollIntoView({ block: "nearest" });
      } finally {
        submit.disabled = false;
        tabs.forEach(tab => { tab.disabled = false; });
        submit.textContent = buttonTitle();
      }
    });
  }

  if (one(".archive")) archive(one(".archive"));
  all(".email .copy").forEach(button => {
    const status = one(".copy-feedback", button);
    let reset;
    button.addEventListener("click", async () => {
      const email = one("a", button.parentElement);
      clearTimeout(reset);
      try {
        await navigator.clipboard.writeText(email.textContent.trim());
        status.textContent = "Copied";
      } catch {
        const range = document.createRange();
        range.selectNodeContents(email);
        getSelection().removeAllRanges();
        getSelection().addRange(range);
        status.textContent = "Address selected";
      }
      reset = setTimeout(() => { status.textContent = ""; }, 2200);
    });
  });

  if (!window.HTMLDialogElement || !HTMLDialogElement.prototype.showModal) return;
  all("[data-close]").forEach(btn => btn.addEventListener("click", () => btn.closest("dialog").close()));
  all("dialog").forEach(dialog => dialog.addEventListener("click", e => {
    if (e.target !== dialog) return;
    const rect = dialog.getBoundingClientRect();
    if (e.clientX < rect.left || e.clientX > rect.right || e.clientY < rect.top || e.clientY > rect.bottom) dialog.close();
  }));

  const burger = one(".burger");
  const menu = one("#mobile-menu");
  burger.addEventListener("click", () => {
    burger.setAttribute("aria-expanded", "true");
    menu.showModal();
  });
  menu.addEventListener("close", () => burger.setAttribute("aria-expanded", "false"));
  menu.addEventListener("click", e => { if (e.target.closest("a")) menu.close(); });
  matchMedia("(min-width:801px)").addEventListener("change", e => {
    if (e.matches && menu.open) menu.close();
  });
  inquiry(one("#quick-inquiry"));
  if (one(".poster")) film(one(".poster"));
})();
