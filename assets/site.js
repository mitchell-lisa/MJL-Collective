// Menu, the work submenu, and the two inquiry forms.
// Nothing runs on scroll. The marquee is CSS.
(function () {
  var btn = document.querySelector(".menu-btn");
  var drawer = document.getElementById("drawer");
  if (!btn || !drawer) return;
  var body = document.body, root = document.documentElement, y = 0, isOpen = false;
  function others(on) {
    for (var el = body.firstElementChild; el; el = el.nextElementSibling) {
      if (el === drawer || el.tagName === "HEADER" || el.tagName === "SCRIPT") continue;
      if (on) el.setAttribute("inert", ""); else el.removeAttribute("inert");
    }
  }
  function set(open, keepFocus) {
    if (open === isOpen) return;
    isOpen = open;
    if (open) {
      y = window.scrollY || root.scrollTop || 0;
      body.style.top = -y + "px";
      body.classList.add("menu-open");
    } else {
      body.classList.remove("menu-open");
      body.style.top = "";
      var sb = root.style.scrollBehavior;
      root.style.scrollBehavior = "auto";
      window.scrollTo(0, y);
      root.style.scrollBehavior = sb;
    }
    drawer.classList.toggle("open", open);
    others(open);
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    btn.textContent = open ? "Close" : "Menu";
    if (open) { var first = drawer.querySelector("a"); if (first) first.focus({ preventScroll: true }); }
    else if (!keepFocus) btn.focus({ preventScroll: true });
  }
  btn.addEventListener("click", function () { set(!isOpen); });
  drawer.addEventListener("click", function (e) { if (e.target.closest && e.target.closest("a")) set(false, true); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && isOpen) set(false); });
  addEventListener("resize", function () { if (innerWidth > 1080) set(false, true); });
  addEventListener("pageshow", function () { if (isOpen) set(false, true); });
})();

(function () {
  function bind(item, isDrawer) {
    var btn = item.querySelector(".sub-toggle");
    var sub = item.querySelector(":scope > .sub");
    if (!btn || !sub) return;
    function setOpen(on) {
      item.classList.toggle("open", on);
      btn.setAttribute("aria-expanded", on ? "true" : "false");
      if (isDrawer) {
        if (on) sub.removeAttribute("hidden");
        else sub.setAttribute("hidden", "");
      }
    }
    if (isDrawer && item.classList.contains("open")) setOpen(true);
    btn.addEventListener("click", function (e) {
      e.preventDefault();
      e.stopPropagation();
      setOpen(btn.getAttribute("aria-expanded") !== "true");
    });
    if (!isDrawer) {
      item.addEventListener("mouseenter", function () { setOpen(true); });
      item.addEventListener("mouseleave", function () { setOpen(false); });
      item.addEventListener("focusin", function () { setOpen(true); });
      item.addEventListener("focusout", function (e) {
        if (!item.contains(e.relatedTarget)) setOpen(false);
      });
      document.addEventListener("keydown", function (e) {
        if (e.key === "Escape") setOpen(false);
      });
    }
  }
  [].slice.call(document.querySelectorAll(".nav .has-sub")).forEach(function (el) { bind(el, false); });
  [].slice.call(document.querySelectorAll(".drawer .has-sub")).forEach(function (el) { bind(el, true); });
})();

(function () {
  function wire(form, sending, restore) {
    var button = form.querySelector("button");
    var note = form.querySelector(".cf-note");
    var sent = form.querySelector(".cf-sent");
    var grid = form.querySelector(".cf-grid");
    var foot = form.querySelector(".cf-foot");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var payload = {};
      new FormData(form).forEach(function (v, k) { payload[k] = v; });
      button.disabled = true;
      button.textContent = sending;
      note.hidden = true;
      fetch("/api/contact", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) })
        .then(function (r) { if (!r.ok) throw new Error("send failed"); grid.hidden = true; foot.hidden = true; sent.hidden = false; form.reset(); })
        .catch(function () { note.hidden = false; button.disabled = false; button.textContent = restore; });
    });
  }
  var contact = document.getElementById("cf");
  if (contact) {
    var params = new URLSearchParams(location.search);
    var type = params.get("type");
    var box = contact.querySelector("textarea[name=message]");
    var hints = {
      business: "A new site, a rebuild, or the updates you want handled.",
      creator: "A site, a shop that stays in sync, or a weekly email.",
      athlete: "A site for the career, highlights, or partner inquiries.",
      musician: "A site for the music, the shows, or the press."
    };
    if (box && hints[type]) box.placeholder = hints[type];
    wire(contact, "Sending", "Send message");
  }
  var preview = document.querySelector(".preview-form");
  if (preview) wire(preview, "Sending", preview.querySelector("button").textContent);
})();
