// Scroll behavior for the work rooms and the client plates. Nothing moves
// for people who ask for reduced motion.
(function () {
  var still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var clamp = function (x) { return x < 0 ? 0 : x > 1 ? 1 : x; };
  var ease = function (a, b, x) { var t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };

  var plates = $$(".plate.focus");
  var rooms = $$(".rooms:not(.flow) .room");
  var G = { vh: innerHeight, roomTops: [], roomsOn: false };
  function measure() {
    var sy = scrollY;
    G.vh = innerHeight;
    G.roomsOn = rooms.length > 0 && !still && innerWidth > 900 && G.vh >= 620;
    if (rooms.length) {
      var box = rooms[0].parentNode.getBoundingClientRect().top + sy, acc = 0;
      G.roomTops = rooms.map(function (el) { var t = box + acc; acc += el.offsetHeight; return t; });
    }
  }
  var last = new Map();
  function put(el, name, val) {
    if (!el) return;
    var k = last.get(el) || {}; if (k[name] === val) return;
    k[name] = val; last.set(el, k); el.style[name] = val;
  }
  function flag(el, cls, on) { if (el.classList.contains(cls) !== on) el.classList.toggle(cls, on); }

  var seen = new Set();
  if ("IntersectionObserver" in window && !still) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) seen.add(e.target); else seen.delete(e.target); });
      tick();
    }, { rootMargin: "10% 0px" });
    plates.forEach(function (el) {
      var device = el.classList.contains("d") || el.classList.contains("p");
      var target = device ? el : el.querySelector("picture");
      if (target) { target.style.opacity = ".4"; target.style.transform = "translate3d(0,18px,0)"; }
      io.observe(el);
    });
  }
  if ("IntersectionObserver" in window) {
    var pre = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var img = e.target; pre.unobserve(img);
        var go = function () { if (img.decode) img.decode().catch(function () {}); };
        if (img.complete) go(); else img.addEventListener("load", go, { once: true });
      });
    }, { rootMargin: "200% 0px" });
    $$(".room img, .plate img, .ba img").forEach(function (i) { pre.observe(i); });
  }

  var loops = $$("video.loop");
  if (loops.length && "IntersectionObserver" in window && !still) {
    var warm = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.preload = "auto"; warm.unobserve(e.target); } });
    }, { rootMargin: "100% 0px" });
    var want = new Set(), idle = 0;
    function start() {
      want.forEach(function (v) {
        v.muted = true; v.defaultMuted = true;
        if (v.paused) { var pr = v.play(); if (pr && pr.catch) pr.catch(function () {}); }
      });
    }
    addEventListener("scroll", function () { clearTimeout(idle); idle = setTimeout(start, 200); }, { passive: true });
    var show = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) want.add(v);
        else { want.delete(v); if (!v.paused) v.pause(); }
      });
      clearTimeout(idle); idle = setTimeout(start, 200);
    }, { threshold: 0.25 });
    loops.forEach(function (v) {
      v.muted = true;
      v.addEventListener("playing", function () { v.classList.add("on"); }, { once: true });
      warm.observe(v); show.observe(v);
    });
  } else loops.forEach(function (v) { v.remove(); });

  var queued = false;
  function frame() {
    queued = false;
    var sy = scrollY, vh = G.vh;
    if (seen.size) {
      var reads = [];
      seen.forEach(function (el) { reads.push([el, el.getBoundingClientRect()]); });
      reads.forEach(function (rb) {
        var b = rb[1], cc = (b.top + Math.min(b.height, vh) * .35) / vh, ff = ease(.62, .98, cc);
        var device = rb[0].classList.contains("d") || rb[0].classList.contains("p");
        var pic = device ? rb[0] : rb[0].querySelector("picture");
        put(pic, "opacity", (1 - ff * .6).toFixed(3));
        put(pic, "transform", "translate3d(0," + (ff * 18).toFixed(1) + "px,0)");
        flag(rb[0], "clear", ff === 0);
      });
    }
    if (G.roomsOn) {
      for (var k = 0; k < rooms.length; k++) {
        var top = G.roomTops[k] - sy;
        var nxt = k + 1 < rooms.length ? G.roomTops[k + 1] - sy : vh * 2;
        var near = top < vh * 1.2 && nxt > -vh * .2;
        flag(rooms[k], "near", near);
        flag(rooms[k], "covered", nxt <= 0);
        if (!near) continue;
        var come = ease(0, 1, 1 - Math.max(0, top) / vh);
        var go = ease(0, 1, 1 - nxt / vh);
        var rin = rooms[k].firstElementChild;
        put(rin, "opacity", ((.4 + .6 * come) * (1 - .88 * go)).toFixed(3));
        put(rin, "transform", "translate3d(0," + ((1 - come) * 48).toFixed(1) + "px,0)");
      }
    }
  }
  function tick() { if (!queued) { queued = true; requestAnimationFrame(frame); } }
  addEventListener("scroll", tick, { passive: true });
  var rq = false;
  addEventListener("resize", function () { if (rq) return; rq = true; requestAnimationFrame(function () { rq = false; measure(); frame(); }); }, { passive: true });
  addEventListener("load", function () { measure(); frame(); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { measure(); frame(); });
  measure();
  frame();
})();

// Before and after: the range input is the control, so it works with a
// finger, a mouse and the arrow keys.
(function () {
  [].slice.call(document.querySelectorAll(".ba-range")).forEach(function (input) {
    var frame = input.parentNode;
    function set() { frame.style.setProperty("--x", input.value + "%"); input.setAttribute("aria-valuetext", input.value + "% before"); }
    input.addEventListener("input", set);
    set();
  });
})();

// Phone menu: the bar's Menu button opens the drawer of links. The drawer is
// a body-level overlay. While it is open the page
// underneath is pinned in place, which is the scroll lock iOS Safari honours,
// and put back exactly where it was on close.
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
  addEventListener("resize", function () { if (innerWidth > 900) set(false, true); });
  addEventListener("pageshow", function () { if (isOpen) set(false, true); });
})();

// The Capabilities link always navigates. Only its button controls the menu.
(function () {
  document.querySelectorAll(".has-sub").forEach(function (item) {
    var button = item.querySelector(".sub-toggle");
    var menu = item.querySelector(".sub");
    var desktop = item.closest(".nav");
    function setOpen(open) {
      item.classList.toggle("open", open);
      button.setAttribute("aria-expanded", String(open));
      menu.hidden = !open;
    }
    button.addEventListener("click", function () {
      setOpen(!item.classList.contains("open"));
    });
    if (!desktop) return;
    document.addEventListener("click", function (event) {
      if (!item.contains(event.target)) setOpen(false);
    });
    item.addEventListener("focusout", function (event) {
      if (!item.contains(event.relatedTarget)) setOpen(false);
    });
    item.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && item.classList.contains("open")) {
        setOpen(false);
        button.focus();
      }
    });
  });
})();

// Inquiry and contact forms post to /api/contact. The error line is added
// only after a failed send, so the first render is a clean idle form.
(function () {
  var STUDIO = "mitchell@mjlcollective.com";

  function showFormError(form) {
    var foot = form.querySelector(".cf-foot");
    if (!foot) return;
    var note = form.querySelector(".cf-note");
    if (!note) {
      note = document.createElement("p");
      note.className = "cf-note";
      note.appendChild(document.createTextNode("Something went wrong. "));
      var link = document.createElement("a");
      link.href = "mailto:" + STUDIO + "?subject=" + encodeURIComponent("MJL Collective inquiry");
      link.textContent = "Email the studio instead";
      note.appendChild(link);
      note.appendChild(document.createTextNode("."));
      foot.appendChild(note);
    }
    note.hidden = false;
  }

  function postForm(form, payload, button, label) {
    var sent = form.querySelector(".cf-sent");
    var grid = form.querySelector(".cf-grid");
    var foot = form.querySelector(".cf-foot");
    var note = form.querySelector(".cf-note");
    if (note) note.hidden = true;
    button.disabled = true;
    button.textContent = "Sending";
    fetch("/api/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    })
      .then(function (r) {
        if (!r.ok) throw new Error("send failed");
        grid.hidden = true;
        foot.hidden = true;
        sent.hidden = false;
        form.reset();
      })
      .catch(function () {
        showFormError(form);
        button.disabled = false;
        button.textContent = label;
      });
  }

  function wireInquiry(form) {
    var service = form.elements.namedItem("service");
    var requested = new URLSearchParams(window.location.search).get("service");
    if (service && requested && !service.value) {
      service.value = requested;
      if (!service.value) service.selectedIndex = 0;
    }
    var button = form.querySelector("button");
    var label = button.textContent;
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var payload = {};
      new FormData(form).forEach(function (v, k) { payload[k] = v; });
      // Keep the existing contact API. Send the visible selection with the inquiry.
      if (service && service.value) {
        payload.message = service.selectedOptions[0].textContent + "\n\n" + payload.message;
      }
      delete payload.service;
      if (form.dataset.from) {
        payload.message = "Page: " + form.dataset.from + "\n\n" + payload.message;
      }
      postForm(form, payload, button, label);
    });
  }

  var forms = [].slice.call(document.querySelectorAll("form.inquiry-form"));
  var contact = document.getElementById("cf");
  if (contact && forms.indexOf(contact) === -1) forms.push(contact);
  forms.forEach(wireInquiry);

  [].slice.call(document.querySelectorAll(".preview-form")).forEach(function (form) {
    var button = form.querySelector("button");
    var label = button.textContent;
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var payload = {};
      new FormData(form).forEach(function (v, k) { payload[k] = v; });
      postForm(form, payload, button, label);
    });
  });
})();
