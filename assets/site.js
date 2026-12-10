/* Navigation, the phone menu, and the inquiry form.
   No scroll effects. Reduced motion is the default because nothing animates
   except the menu fade, which is removed when reduced motion is requested. */
(function () {
  var btn = document.querySelector(".menu-btn");
  var drawer = document.getElementById("drawer");
  if (!btn || !drawer) return;
  var body = document.body;
  var root = document.documentElement;
  var y = 0;
  var isOpen = false;

  function others(on) {
    for (var el = body.firstElementChild; el; el = el.nextElementSibling) {
      if (el === drawer || el.tagName === "HEADER" || el.tagName === "SCRIPT") continue;
      if (on) el.setAttribute("inert", "");
      else el.removeAttribute("inert");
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
    if (open) {
      var first = drawer.querySelector("a");
      if (first) first.focus({ preventScroll: true });
    } else if (!keepFocus) {
      btn.focus({ preventScroll: true });
    }
  }

  btn.addEventListener("click", function () { set(!isOpen); });
  drawer.addEventListener("click", function (e) {
    if (e.target.closest && e.target.closest("a")) set(false, true);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && isOpen) set(false);
  });
  addEventListener("resize", function () { if (innerWidth >= 1180) set(false, true); });
  addEventListener("pageshow", function () { if (isOpen) set(false, true); });
})();

/* Dropdowns. The submenu is inside the item, with no gap, so a pointer can
   move onto a link and click it. Keyboard: arrows move inside, Escape closes.
   Touch: the button opens the list. The parent link still goes to its page. */
(function () {
  function linksOf(sub) {
    return [].slice.call(sub.querySelectorAll("a"));
  }

  function bind(item, isDrawer) {
    var toggle = item.querySelector(":scope > .sub-toggle, :scope > .drawer-row .sub-toggle");
    var sub = item.querySelector(":scope > .sub");
    var parentLink = item.querySelector(":scope > a, :scope > .drawer-row > a");
    if (!toggle || !sub) return;

    function setOpen(on) {
      item.classList.toggle("open", on);
      toggle.setAttribute("aria-expanded", on ? "true" : "false");
      if (isDrawer) {
        if (on) sub.removeAttribute("hidden");
        else sub.setAttribute("hidden", "");
      }
    }

    if (isDrawer && item.classList.contains("open")) setOpen(true);

    var openBeforePointer = false;
    toggle.addEventListener("mousedown", function () {
      openBeforePointer = item.classList.contains("open");
    });
    toggle.addEventListener("click", function (e) {
      e.preventDefault();
      e.stopPropagation();
      // Drawer: pointer and keyboard both toggle, so Enter can open and close.
      // Desktop pointer: read the state from mousedown, before focus opens it.
      // Desktop keyboard: Enter toggles as well.
      var next = isDrawer || e.detail === 0
        ? toggle.getAttribute("aria-expanded") !== "true"
        : !openBeforePointer;
      setOpen(next);
      if (next && !isDrawer) {
        var first = linksOf(sub)[0];
        if (first) first.focus();
      }
    });

    var fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
    var closeTimer = 0;
    if (!isDrawer && fine) {
      item.addEventListener("mouseenter", function () {
        clearTimeout(closeTimer);
        setOpen(true);
      });
      item.addEventListener("mouseleave", function () {
        clearTimeout(closeTimer);
        closeTimer = setTimeout(function () { setOpen(false); }, 280);
      });
    }
    if (!isDrawer) {
      item.addEventListener("focusin", function () { setOpen(true); });
      item.addEventListener("focusout", function (e) {
        if (!item.contains(e.relatedTarget)) setOpen(false);
      });
    }

    function onKey(e) {
      var links = linksOf(sub);
      if (!links.length) return;
      var i = links.indexOf(document.activeElement);
      if (e.key === "Escape") {
        setOpen(false);
        if (parentLink) parentLink.focus();
        return;
      }
      if (e.key === "ArrowDown") {
        e.preventDefault();
        setOpen(true);
        var next = i < 0 ? 0 : Math.min(links.length - 1, i + 1);
        links[next].focus();
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        setOpen(true);
        var prev = i < 0 ? links.length - 1 : Math.max(0, i - 1);
        links[prev].focus();
      } else if (e.key === "Home" && i >= 0) {
        e.preventDefault();
        links[0].focus();
      } else if (e.key === "End" && i >= 0) {
        e.preventDefault();
        links[links.length - 1].focus();
      }
    }
    item.addEventListener("keydown", onKey);
  }

  [].slice.call(document.querySelectorAll(".nav .has-sub")).forEach(function (el) { bind(el, false); });
  [].slice.call(document.querySelectorAll(".drawer .has-sub")).forEach(function (el) { bind(el, true); });

  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    [].slice.call(document.querySelectorAll(".nav .has-sub.open")).forEach(function (item) {
      item.classList.remove("open");
      var t = item.querySelector(".sub-toggle");
      if (t) t.setAttribute("aria-expanded", "false");
    });
  });
})();

/* Inquiry form. Deep links preselect an audience and an interest.
   Example: /contact?audience=creator&interest=newsletters */
(function () {
  var form = document.getElementById("cf");
  if (!form) return;
  var params = new URLSearchParams(location.search);
  var legacy = {
    business: "business", businesses: "business",
    creator: "creator", creators: "creator",
    athlete: "athlete", athletes: "athlete",
    musician: "musician", musicians: "musician",
    agency: "agency", agencies: "agency"
  };
  var audience = params.get("audience") || legacy[params.get("type") || ""] || "";
  var interest = params.get("interest") || "";
  var select = form.querySelector("select[name=audience]");
  if (select && audience) {
    [].slice.call(select.options).forEach(function (opt) {
      if (opt.value === audience) opt.selected = true;
    });
  }
  if (interest) {
    var box = form.querySelector('input[name="interest"][value="' + interest + '"]');
    if (box) box.checked = true;
  }

  var identityLabel = form.querySelector("[data-identity-label]");
  function syncIdentity() {
    if (!identityLabel || !select) return;
    identityLabel.textContent = select.value === "agency" ? "Agency or roster" : "Business or public name";
  }
  if (select) select.addEventListener("change", syncIdentity);
  syncIdentity();

  var linkInput = form.querySelector("input[name=link]");
  var previewBox = form.querySelector('input[name="interest"][value="preview"]');
  function syncPreview() {
    if (!linkInput || !previewBox) return;
    var on = previewBox.checked;
    linkInput.required = on;
    var hint = form.querySelector("[data-link-hint]");
    if (hint) hint.hidden = !on;
  }
  if (previewBox) previewBox.addEventListener("change", syncPreview);
  syncPreview();

  var button = form.querySelector("button[type=submit]");
  var note = form.querySelector(".cf-note");
  var sent = form.querySelector(".cf-sent");
  var grid = form.querySelector(".cf-grid");
  var foot = form.querySelector(".cf-foot");
  var label = button ? button.textContent : "Send";

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!form.reportValidity()) return;
    var payload = {};
    var interests = [];
    new FormData(form).forEach(function (v, k) {
      if (k === "interest") interests.push(v);
      else payload[k] = v;
    });
    payload.interests = interests;
    button.disabled = true;
    button.textContent = "Sending";
    note.hidden = true;
    fetch("/api/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(payload)
    }).then(function (r) {
      if (!r.ok) return r.json().catch(function () { return {}; }).then(function (body) {
        throw new Error(body.error || "Send failed");
      });
      grid.hidden = true;
      foot.hidden = true;
      sent.hidden = false;
      sent.focus();
    }).catch(function (err) {
      note.hidden = false;
      var msg = note.querySelector("[data-err]");
      if (msg) msg.textContent = err.message && err.message !== "Send failed" ? err.message : "Something went wrong.";
      button.disabled = false;
      button.textContent = label;
    });
  });
})();

/* Pause the client row until it is fully on screen, so it does not slide under the bar. */
(function () {
  var track = document.querySelector(".trusted-track");
  var view = document.querySelector(".trusted-view");
  if (!track || !view || !("IntersectionObserver" in window)) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  track.style.animationPlayState = "paused";
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      track.style.animationPlayState = entry.intersectionRatio > 0.98 ? "running" : "paused";
    });
  }, { threshold: [0, 0.98, 1] });
  io.observe(view);
})();
