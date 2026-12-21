// 3D tilt that follows the mouse
const still = matchMedia("(prefers-reduced-motion: reduce)").matches;

if (!still && matchMedia("(hover: hover)").matches) {
  document.querySelectorAll(".tilt").forEach((el) => {
    const max = el.classList.contains("project") ? 4 : 12;
    el.addEventListener("mousemove", (event) => {
      const box = el.getBoundingClientRect();
      const x = (event.clientX - box.left) / box.width - 0.5;
      const y = (event.clientY - box.top) / box.height - 0.5;
      el.style.transform = `perspective(900px) rotateX(${-y * max}deg) rotateY(${x * max}deg)`;
    });
    el.addEventListener("mouseleave", () => (el.style.transform = ""));
  });
}
