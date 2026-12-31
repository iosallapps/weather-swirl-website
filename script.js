// The film of the storm and its slider, and the layers of the map. Without this file the page still reads whole.
(() => {
  const calm = matchMedia("(prefers-reduced-motion: reduce)");

  // The film
  const film = document.querySelector(".sky video");
  const bar = document.querySelector(".time-bar");
  if (film && bar) {
    const play = bar.querySelector(".play");
    const slider = bar.querySelector("input");
    const steps = Number(slider.max);
    let wants = false; // the visitor wants it to run
    let held = false; // a finger is on the slider
    let target = null; // where the slider asked for, while the film is still on its way there
    let inView = true;

    const load = () => {
      if (!film.src) film.src = matchMedia("(min-width: 800px)").matches ? film.dataset.wide : film.dataset.tall;
    };
    const place = (share) => slider.style.setProperty("--at", `calc(20px + (100% - 40px) * ${share})`);
    const label = () => {
      play.classList.toggle("playing", wants);
      play.setAttribute("aria-label", wants ? play.dataset.pause : play.dataset.play);
    };
    const run = () => {
      if (wants && !held && inView && !document.hidden) {
        load();
        film.play().catch(() => { wants = false; label(); });
      } else film.pause();
    };
    const follow = () => {
      if (!held && target === null && film.duration) {
        const share = film.currentTime / film.duration;
        slider.value = Math.round(share * steps);
        place(share);
      }
      if (!film.paused) requestAnimationFrame(follow);
    };
    const seek = () => {
      if (target === null || film.seeking || !film.duration) return;
      film.currentTime = target * film.duration * 0.999;
      target = null;
    };

    film.addEventListener("loadeddata", () => film.classList.add("on"));
    film.addEventListener("loadedmetadata", seek);
    film.addEventListener("seeked", seek);
    film.addEventListener("play", () => requestAnimationFrame(follow));
    play.addEventListener("click", () => { wants = !wants; label(); run(); });
    slider.addEventListener("input", () => {
      load();
      if (film.preload !== "auto") { film.preload = "auto"; if (!film.readyState) film.load(); }
      target = slider.value / steps;
      place(target);
      seek();
    });
    slider.addEventListener("pointerdown", () => { held = true; run(); });
    for (const end of ["pointerup", "pointercancel"]) addEventListener(end, () => { if (held) { held = false; run(); } });
    // With the keys a visitor looks for one moment: the film stays there.
    slider.addEventListener("keydown", (event) => { if (event.key !== "Tab") { wants = false; label(); run(); } });
    new IntersectionObserver(([entry]) => { inView = entry.isIntersecting; run(); }).observe(film);
    document.addEventListener("visibilitychange", run);
    calm.addEventListener("change", () => { if (calm.matches) { wants = false; label(); run(); } });

    place(0);
    bar.hidden = false;
    const start = () => {
      if (calm.matches || navigator.connection?.saveData) return;
      wants = true;
      label();
      run();
    };
    if (document.readyState === "complete") setTimeout(start, 300);
    else addEventListener("load", () => setTimeout(start, 300));
  }

  // The layers
  const list = document.querySelector(".tabs");
  if (list) {
    const tabs = [...list.children];
    const screens = [...document.querySelectorAll(".map-phone .screen")];
    const notes = [...document.querySelectorAll(".layer")];
    const show = (tab) => {
      if (tab.getAttribute("aria-selected") === "true") return;
      const layer = tab.dataset.layer;
      for (const other of tabs) {
        other.setAttribute("aria-selected", String(other === tab));
        other.tabIndex = other === tab ? 0 : -1;
      }
      for (const note of notes) note.classList.toggle("on", note.dataset.layer === layer);
      for (const screen of screens) {
        screen.toggleAttribute("data-was", screen.hasAttribute("data-on"));
        screen.toggleAttribute("data-on", screen.dataset.layer === layer);
        screen.toggleAttribute("data-moves", screen.dataset.layer === layer);
      }
    };
    // Hidden screens are not fetched by the browser on its own: get them once the map is near.
    new IntersectionObserver((entries, watch) => {
      if (!entries.some((entry) => entry.isIntersecting)) return;
      watch.disconnect();
      for (const image of document.querySelectorAll(".map-phone .screen img")) image.loading = "eager";
    }, { rootMargin: "400px" }).observe(list);
    list.addEventListener("click", (event) => { const tab = event.target.closest("[role=tab]"); if (tab) show(tab); });
    list.addEventListener("keydown", (event) => {
      const at = tabs.indexOf(document.activeElement);
      const to = { ArrowRight: at + 1, ArrowDown: at + 1, ArrowLeft: at - 1, ArrowUp: at - 1, Home: 0, End: tabs.length - 1 }[event.key];
      if (at < 0 || to === undefined) return;
      event.preventDefault();
      const tab = tabs[(to + tabs.length) % tabs.length];
      tab.focus();
      show(tab);
    });
  }
})();
