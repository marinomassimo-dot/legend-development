// Only the public edition loads this script. Preserve the open record on refresh.
(() => {
  const script = document.currentScript;
  if (!script || !["http:", "https:"].includes(location.protocol)) return;
  const current = script.dataset.revision;
  const url = new URL("revisione.json", script.src);
  const interval = 10 * 60 * 1000;
  let lastCheck = 0;
  let checking = false;
  let notified = false;
  async function checkEdition() {
    if (checking || notified || document.hidden || Date.now() - lastCheck < interval) return;
    checking = true;
    lastCheck = Date.now();
    try {
      const response = await fetch(url, {cache: "no-store", credentials: "same-origin"});
      if (!response.ok) return;
      const edition = await response.json();
      if (!/^[a-f0-9]{40}$/.test(edition.revision) || edition.revision === current) return;
      notified = true;
      const note = document.createElement("aside");
      note.setAttribute("role", "status");
      note.setAttribute("aria-label", "Aggiornamento dell’atlante");
      note.style.cssText = "padding:.7rem 5%;background:#e3f0e4;color:#163d33;font:16px/1.5 system-ui";
      const refresh = document.createElement("button");
      refresh.textContent = "Apri la nuova revisione";
      refresh.style.cssText = "margin:.2rem .6rem;padding:.35rem .7rem;border:1px solid #195843;background:white;color:#195843;border-radius:4px;cursor:pointer";
      refresh.addEventListener("click", () => location.reload());
      note.append("È disponibile un aggiornamento dell’Atlante LEGEND. ", refresh);
      document.body.prepend(note);
    } catch {
      // A saved copy remains readable while the public site is unreachable.
    } finally {
      checking = false;
    }
  }
  window.addEventListener("pageshow", checkEdition);
  document.addEventListener("visibilitychange", checkEdition);
  window.setInterval(checkEdition, interval);
  checkEdition();
})();
