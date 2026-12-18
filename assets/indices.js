(() => {
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");

  function workIndex(section) {
    const preview = section.querySelector(".work-preview");
    const links = [...section.querySelectorAll(".work-list a")];
    const images = links.map(link => link.querySelector("img"));
    const wide = matchMedia("(min-width: 761px) and (scripting: enabled)");
    let current = -1;

    function show(index) {
      if (current === index) return;
      if (current >= 0) {
        links[current].classList.remove("current");
        images[current].classList.remove("current");
      }
      links[index].classList.add("current");
      images[index].classList.add("current");
      current = index;
    }

    // Reuse each thumbnail in the sticky preview on larger screens.
    function layout() {
      images.forEach((image, i) => {
        if (wide.matches) preview.append(image);
        else links[i].prepend(image);
      });
    }
    links.forEach((link, i) => {
      link.addEventListener("pointerenter", event => {
        if (event.pointerType !== "touch") show(i);
      });
      link.addEventListener("focus", () => show(i));
    });
    const target = () => show(Math.max(0, links.indexOf(document.getElementById(location.hash.slice(1)))));
    wide.addEventListener("change", layout);
    window.addEventListener("hashchange", target);
    layout();
    target();
  }

  // One flight of 54 steps. Change its profile without a continuous render loop.
  function staircase(svg) {
    const steps = Array.from({ length: 54 }, () =>
      svg.appendChild(document.createElementNS("http://www.w3.org/2000/svg", "path"))
    );
    const profiles = {
      digital:      [1.19, 2.36,  33, .96, .02,  .09, .44, .66],
      email:        [1.47, 1.59, 390, .31, .04, -.22, .25, .13],
      brand:        [ .84, 3.56,  80, .65, .42,  .73, .67,   0],
      partnerships: [1.09, 2.49, 113, .70, .80, -.66, .12,   0],
      intelligence: [1.80,  .09, 420, .21, .15,  .90, .38, .20],
      analytics:    [ .65, 3.14, 305, .84, .27, -.21, .48, .22]
    };

    function draw([turns, phase, lift, pitch, fold, tilt, opening, taper]) {
      const { sin, cos, PI } = Math;
      const inner = 33 + opening * 110;
      function point(u, radius) {
        const angle = phase + u * turns * 2 * PI;
        const r = radius * (.98 + fold * .28 * cos(u * 2 * PI)) * (1 - taper + u * taper);
        const x = r * cos(angle);
        const y = r * sin(angle) * pitch + lift * (u - .5) + fold * (radius - 110) * sin(angle * 2 + phase);
        return [(x * cos(tilt) - y * sin(tilt)).toFixed(2), (y * cos(tilt) + x * sin(tilt)).toFixed(2)];
      }
      steps.forEach((step, i) => {
        const a = i / steps.length, b = (i + .65) / steps.length;
        step.setAttribute("d", "M" + [point(a, inner), point(a, 182), point(b, 182), point(b, inner)].join("L") + "Z");
      });
      const box = svg.getBBox();
      const size = Math.max(box.width, box.height) * 1.04;
      svg.setAttribute("viewBox", [box.x + (box.width - size) / 2, box.y + (box.height - size) / 2, size, size].join(" "));
    }

    let state = profiles.digital, target = state, frame;
    draw(state);
    return id => {
      const next = profiles[id];
      if (!next || target === next) return;
      cancelAnimationFrame(frame);
      target = next;
      const from = state, start = performance.now();
      function tick(now) {
        const t = reduced.matches ? 1 : Math.max(0, Math.min(1, (now - start) / 850));
        state = from.map((v, i) => v + (next[i] - v) * t * t * (3 - 2 * t));
        draw(state);
        if (t < 1) frame = requestAnimationFrame(tick);
      }
      frame = requestAnimationFrame(tick);
    };
  }

  function serviceIndex(section) {
    const show = staircase(section.querySelector("svg"));
    const rows = section.querySelectorAll(".offering");
    rows.forEach(row => {
      const panel = row.querySelector("details");
      row.addEventListener("pointerenter", event => {
        if (event.pointerType !== "touch") show(row.id);
      });
      row.addEventListener("focusin", () => show(row.id));
      panel.addEventListener("toggle", () => {
        if (panel.open) show(row.id);
      });
    });
    // Support the original capability fragments, including aliases such as #websites.
    function followFragment() {
      const row = document.getElementById(location.hash.slice(1))?.closest(".offering");
      if (row) {
        row.querySelector("details").open = true;
        show(row.id);
      }
    }
    window.addEventListener("hashchange", followFragment);
    followFragment();
  }

  const work = document.querySelector(".work-index");
  const services = document.querySelector(".service-index");
  if (work) workIndex(work);
  if (services) serviceIndex(services);
})();
