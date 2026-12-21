// Kiekkoloki site script: mobile menu, photo lightbox + form handling.
// Forms post JSON to FORM_ENDPOINT. Until a backend exists it stays empty,
// and the form shows a notice plus a ready-made email instead of pretending to send.
{
  const FORM_ENDPOINT = ""; // e.g. "/api/lead" once the Cloudflare function is live

  const btn = document.querySelector(".menu-btn");
  const links = document.getElementById("nav-links");
  if (btn && links) {
    btn.addEventListener("click", () => {
      const open = links.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }


  // Photo lightbox (about page). Links work as plain image links without JS.
  const shots = document.querySelectorAll("a.shot");
  if (shots.length && window.HTMLDialogElement) {
    const dlg = document.createElement("dialog");
    dlg.className = "lightbox";
    const close = document.createElement("button");
    close.type = "button";
    close.textContent = "×";
    close.setAttribute("aria-label", document.documentElement.lang === "en" ? "Close" : "Sulje");
    const img = document.createElement("img");
    const cap = document.createElement("p");
    dlg.append(close, img, cap);
    document.body.append(dlg);
    close.addEventListener("click", () => dlg.close());
    dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
    shots.forEach((a) => a.addEventListener("click", (e) => {
      e.preventDefault();
      img.src = a.href;
      img.alt = a.querySelector("img").alt;
      cap.textContent = a.dataset.caption || "";
      dlg.showModal();
    }));
  }

  const lang = document.documentElement.lang === "en" ? "en" : "fi";
  const T = {
    fi: {
      sending: "Lähetetään…",
      ok: "Kiitos! Viesti on vastaanotettu. Palaan asiaan kahden arkipäivän sisällä.",
      err: "Lähetys ei onnistunut. Kokeile uudelleen tai lähetä sähköpostia osoitteeseen ",
      missing: "Täytä pakolliset kentät (*).",
      notLive: "Lomaketta ei ole vielä kytketty, joten mitään ei lähetetty. Voit lähettää samat tiedot sähköpostilla: ",
      mailLink: "avaa valmis sähköposti",
    },
    en: {
      sending: "Sending…",
      ok: "Thank you! Your message has been received. I will get back to you within two working days.",
      err: "Sending failed. Please try again or email ",
      missing: "Please fill in the required fields (*).",
      notLive: "This form is not connected yet, so nothing was sent. You can send the same details by email: ",
      mailLink: "open a ready-made email",
    },
  }[lang];

  document.querySelectorAll("form[data-form]").forEach((form) => {
    const status = form.querySelector(".form-status");
    const to = form.dataset.mail || "info@kiekkoloki.fi";
    const show = (cls, text, link) => {
      status.hidden = false;
      status.className = "form-status " + cls;
      status.textContent = text;
      if (link) {
        const a = document.createElement("a");
        a.href = link.href;
        a.textContent = link.text;
        status.append(a, document.createTextNode(" (" + to + ")."));
      }
    };
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (!form.checkValidity()) { show("err", T.missing); form.reportValidity(); return; }
      const data = Object.fromEntries(new FormData(form).entries());
      if (data.website) return; // honeypot filled: silently drop bots
      delete data.website;
      data.form = form.dataset.form;
      data.lang = lang;
      data.page = location.pathname;

      if (!FORM_ENDPOINT) {
        const lines = Object.entries(data).map(([k, v]) => k + ": " + v).join("\n");
        const subject = (form.dataset.form === "pilot" ? "Kiekkoloki pilot: " : "Kiekkoloki: ") + (data.club || data.name || "");
        show("info", T.notLive, { href: "mailto:" + to + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines), text: T.mailLink });
        return;
      }
      const submit = form.querySelector("[type=submit]");
      const label = submit.textContent;
      submit.disabled = true; submit.textContent = T.sending;
      try {
        const res = await fetch(FORM_ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data) });
        if (!res.ok) throw new Error(res.status);
        form.reset();
        show("ok", T.ok);
      } catch (_) {
        show("err", T.err + to + ".");
      } finally {
        submit.disabled = false; submit.textContent = label;
      }
    });
  });
}
