const sheets = document.querySelectorAll(".sheet");
const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

// Opening scene: home page only, once per visit. Click to skip.
const isHome = document.querySelector(".hero") !== null;

function endIntro() {
  const desk = document.querySelector(".desk");
  if (desk.classList.contains("leaving")) return; // already closing
  desk.classList.add("leaving");                  // 1. fade the sheets out
  setTimeout(() => {
    document.body.classList.remove("intro");      // 2. move them to the background
    desk.classList.remove("leaving");             // 3. fade them back in softly
  }, 900);
}

if (isHome && !calm && !sessionStorage.getItem("introSeen")) {
  sessionStorage.setItem("introSeen", "yes");
  document.body.classList.add("intro");
  document.querySelector(".desk").addEventListener("click", endIntro);
  setTimeout(endIntro, 3200);
}

// Depth effect: sheets move a little with the mouse
if (!calm) {
  addEventListener("mousemove", (event) => {
    const x = event.clientX / innerWidth - 0.5;
    const y = event.clientY / innerHeight - 0.5;
    sheets.forEach((sheet, i) => {
      const depth = 20 + (i % 3) * 18; // nearer sheets move more
      sheet.style.setProperty("--mx", `${-x * depth}px`);
      sheet.style.setProperty("--my", `${-y * depth}px`);
    });
  });
}
