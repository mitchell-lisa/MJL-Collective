(() => {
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

  const work = document.querySelector(".work-index");
  if (work) workIndex(work);
})();
