const root = document.body;
const switches = [...document.querySelectorAll("[data-switch]")];
const header = document.querySelector("[data-header]");
const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)");

for (const button of switches) {
  button.addEventListener("click", () => {
    const variant = button.dataset.switch;
    root.dataset.variant = variant;

    for (const candidate of switches) {
      candidate.setAttribute("aria-pressed", String(candidate === button));
    }
  });
}

const updateHeader = () => {
  header?.classList.toggle("is-compact", window.scrollY > window.innerHeight * 0.5);
};

updateHeader();
window.addEventListener("scroll", updateHeader, { passive: true });

if (!reduceMotion.matches && finePointer.matches) {
  window.addEventListener(
    "pointermove",
    (event) => {
      root.style.setProperty("--pointer-x", `${event.clientX}px`);
      root.style.setProperty("--pointer-y", `${event.clientY}px`);
    },
    { passive: true },
  );
}

if (!reduceMotion.matches && !finePointer.matches) {
  const updateTouchField = () => {
    const progress = Math.min(window.scrollY / Math.max(window.innerHeight, 1), 1);
    root.style.setProperty("--pointer-x", "68%");
    root.style.setProperty("--pointer-y", `${32 + progress * 8}%`);
  };

  updateTouchField();
  window.addEventListener("scroll", updateTouchField, { passive: true });
}
