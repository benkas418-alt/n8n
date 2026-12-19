/* Private site layer (D57): Supabase sign-in, account request with an invitation code,
   approval by the super admin, and the dashboard data read from the `snapshots` table.
   Loaded before app.js / value.js, which wait for window.fiReady. */
(() => {
  const cfg = window.FI_CONFIG;
  const SITE = (cfg.siteUrl || location.origin).replace(/\/$/, "");
  const sb = window.supabase.createClient(cfg.supabaseUrl, cfg.supabaseKey, {
    auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true },
  });
  const h = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  let profile = null;
  let celebrate = false; // D146: the sign-in came from the form, so the mascot celebrates
  let release;
  // D127: true while the page runs on the stored copy because the sign-in could not be renewed.
  let fromCopy = false;
  window.FI_READ_ONLY = true;
  window.fiReady = new Promise((resolve) => { release = resolve; });

  /* ---------- Data ---------- */
  // Reads the answer that sw.js stored for the same Supabase request (same URL as supabase-js).
  const DATA_CACHE = "fi-data-v2";
  const PROFILE = "id,email,display_name,role,status";
  async function readCopy(table, params) {
    const url = `${cfg.supabaseUrl}/rest/v1/${table}?${new URLSearchParams(params)}`;
    const res = "caches" in window ? await (await caches.open(DATA_CACHE)).match(url, { ignoreVary: true }) : null;
    if (!res) return null;
    const j = await res.json();
    return Array.isArray(j) ? (j[0] ?? null) : j;
  }

  window.fiGet = async (path) => {
    let key = path.replace(/\?$/, "");
    // Only the default period of a competition is exported.
    if (key.startsWith("/competition/")) key = key.split("?")[0];
    if (fromCopy) {
      const copy = await readCopy("snapshots", { select: "body", path: `eq.${key}` });
      if (!copy) throw new Error("page pas encore enregistrée sur ce téléphone : ouvrez-la une fois avec du réseau");
      return copy.body;
    }
    const { data, error } = await sb.from("snapshots").select("body").eq("path", key).maybeSingle();
    if (error) throw new Error(error.message);
    if (!data) throw new Error("donnée non publiée sur le site en ligne");
    return data.body;
  };

  /* ---------- Sign-in screen ---------- */
  const ERRORS = {
    "Invalid login credentials": "E-mail ou mot de passe incorrect.",
    "Email not confirmed": "Confirmez d'abord votre adresse avec le lien reçu par e-mail.",
    "Database error saving new user": "Code d'invitation invalide, expiré ou déjà utilisé.",
    "User already registered": "Un compte existe déjà avec cette adresse.",
  };
  const fr = (e) => ERRORS[e?.message] || (/rate limit/i.test(e?.message || "") ? "Trop de tentatives. Réessayez dans quelques minutes." : e?.message || "Erreur inconnue.");

  // D145: a ball bouncing over the logo while something loads (hoisted: used before the scene code).
  function loaderHtml(text = "Chargement…") {
    return `<div class="fi-loader" role="status"><div class="fi-bounce" aria-hidden="true"><span class="b"></span><span class="sh"></span></div>
      <div class="fi-brand"><span class="brand-mark fi-mark" aria-hidden="true"><i></i><i></i><i></i></span> Football Intel</div><p class="fi-note">${h(text)}</p></div>`;
  }
  const gate = document.createElement("div");
  gate.id = "fi-gate";
  gate.setAttribute("role", "dialog");
  gate.setAttribute("aria-modal", "true");
  document.body.appendChild(gate);
  document.documentElement.classList.add("fi-locked");
  // D145: an animated loader while the session is checked, instead of an empty screen.
  gate.innerHTML = `<div class="fi-wrap solo">${loaderHtml()}</div>`;

  const MARK = `<span class="brand-mark fi-mark" aria-hidden="true"><i></i><i></i><i></i></span>`;
  /* D146: the 3D mascot made in Blender (web/mascot): a player with locs juggles; a wrong
     password makes him drop the ball, a good one sends it into the sky. Frames come from
     WebP sprite sheets drawn on a canvas, so each clip starts exactly where the last ends. */
  const mascot = (() => {
    const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
    let meta = null, sheets = {}, clip = "idle", i = 0, hold = 0, queue = null, winDone = null, last = 0, started = false;
    const sheet = (k) => new Promise((ok) => {
      const im = new Image(); im.onload = () => { sheets[k] = im; ok(); }; im.onerror = ok; im.src = meta.clips[k].file;
    });
    // The juggling loop first (about 270 KB), the other clips after it, in the background.
    // D148: the drop clip starts like idle frame 40, so a miss waits for frame 39 of the loop.
    const load = () => meta ? Promise.resolve() : fetch("mascot/mascot.json").then((r) => r.json()).then((m) => {
      meta = m;
      return sheet("idle").then(() => { Object.keys(m.clips).filter((k) => k !== "idle").forEach(sheet); });
    });
    function draw() {
      const cv = document.querySelector(".fi-player");
      if (!cv || !meta || !sheets[clip]) return;
      if (cv.width !== meta.w) { cv.width = meta.w; cv.height = meta.h; }
      const ctx = cv.getContext("2d");
      ctx.clearRect(0, 0, meta.w, meta.h);
      ctx.drawImage(sheets[clip], (i % meta.cols) * meta.w, Math.floor(i / meta.cols) * meta.h, meta.w, meta.h, 0, 0, meta.w, meta.h);
      cv.classList.add("on");
    }
    function step() {
      const n = meta.clips[clip].n;
      if (clip === "idle") {
        if (queue === "drop" && i === 39) { queue = null; if (sheets.drop && sheets.recover) { clip = "drop"; i = 0; return; } }
        // D148: the win clip starts on a right-foot touch, which the loop plays at frames 0 and 20.
        if (queue === "win" && (i === n - 1 || i === 19)) {
          queue = null;
          if (sheets.win) { clip = "win"; i = 0; return; }
          if (winDone) { const d = winDone; winDone = null; d(); }
        }
        i = (i + 1) % n;
      } else if (i < n - 1) i += 1;
      else if (clip === "drop") { if (++hold > 14) { hold = 0; clip = "recover"; i = 0; } }
      else if (clip === "recover") { clip = "idle"; i = 0; }
      else if (clip === "win" && winDone) { const d = winDone; winDone = null; d(); }
    }
    function tick(t) {
      requestAnimationFrame(tick);
      if (!meta || document.hidden) return;
      if (t - last < 1000 / meta.fps) return;
      last = t;
      if (!still) step();
      draw();
    }
    return {
      start() {
        if (started) return draw();
        started = true;
        load().then(() => { if (still) { clip = "idle"; i = 6; } draw(); requestAnimationFrame(tick); }).catch(() => {});
      },
      fail() {
        if (still) { clip = "drop"; i = (meta?.clips.drop.n || 1) - 1; return draw(); }
        if (clip === "idle") queue = "drop";
      },
      win() {
        if (still || !meta) return Promise.resolve();
        return new Promise((done) => { winDone = done; if (clip === "idle") queue = "win"; else { clip = "win"; i = 0; } });
      },
    };
  })();
  window.fiMascot = mascot;

  /* D148: anime.js (web/anime.min.js, MIT) for what plain CSS does badly here: the sign-in
     card comes in line by line, shakes on a wrong password and leaves instead of vanishing;
     buttons give a small spring when pressed. Nothing moves when the system asks for less motion. */
  const motion = (() => {
    const A = window.anime;
    const off = !A || matchMedia("(prefers-reduced-motion: reduce)").matches;
    const run = (fn) => { if (off) return Promise.resolve(); try { return fn() || Promise.resolve(); } catch { return Promise.resolve(); } };
    if (!off) {
      const PRESS = ".btn, .chip, .fi-tabs button, nav button, nav a, .tab";
      const back = (el) => A.animate(el, { scale: 1, ease: A.spring({ bounce: 0.5, duration: 380 }) });
      document.addEventListener("pointerdown", (e) => {
        const el = e.target.closest?.(PRESS);
        if (!el || el.disabled) return;
        A.animate(el, { scale: 0.96, duration: 90, ease: "outQuad" });
        const up = () => { back(el); removeEventListener("pointerup", up); removeEventListener("pointercancel", up); };
        addEventListener("pointerup", up); addEventListener("pointercancel", up);
      }, { passive: true });
    }
    return {
      enter(root) {
        run(() => {
          const card = root.querySelector(".fi-card");
          if (!card) return;
          A.animate(card.querySelectorAll(":scope > .fi-brand, :scope > h1, :scope > .fi-tabs, .fi-form > *, :scope > p, :scope > .btn"),
            { opacity: [0, 1], y: [12, 0], delay: A.stagger(45), duration: 420, ease: "outCubic" });
          const spot = root.querySelector(".fi-spot");
          if (spot) A.animate(spot, { opacity: [0, 1], duration: 800, ease: "outQuad" });
        });
      },
      shake(el) { run(() => { if (el) A.animate(el, { x: [0, -9, 8, -6, 4, -2, 0], duration: 460, ease: "inOutSine" }); }); },
      leave(el) {
        return run(() => new Promise((ok) => {
          A.animate(el, { opacity: [1, 0], scale: [1, 1.015], duration: 340, ease: "inQuad", onComplete: () => ok() });
          setTimeout(ok, 600); // never keep the user waiting on an animation
        }));
      },
    };
  })();

  window.fiLoader = loaderHtml;

  function screen(title, body, withScene = true) {
    gate.innerHTML = `<div class="fi-wrap${withScene ? "" : " solo"}">${withScene ? `<div class="fi-art fi-studio"><i class="fi-spot" aria-hidden="true"></i><canvas class="fi-player" aria-hidden="true"></canvas><p class="fi-tag">Les scénarios du week-end, lus avant le coup d'envoi.</p></div>` : ""}
      <div class="fi-card"><div class="fi-brand">${MARK} Football Intel</div><h1>${h(title)}</h1>${body}</div></div>`;
    gate.hidden = false;
    gate.style.removeProperty("opacity");
    gate.style.removeProperty("transform");
    document.documentElement.classList.add("fi-locked");
    bindEyes(gate);
    if (withScene) mascot.start();
    motion.enter(gate);
  }
  // D145: "Afficher" beside every password field.
  const EYE = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>`;
  function pass(name, auto, extra = "") {
    return `<span class="fi-pass"><input name="${name}" type="password" autocomplete="${auto}" ${extra} required><button type="button" class="fi-eye" aria-pressed="false" aria-label="Afficher le mot de passe">${EYE}</button></span>`;
  }
  function bindEyes(root) {
    root.querySelectorAll(".fi-eye").forEach((b) => b.onclick = () => {
      const input = b.previousElementSibling;
      const show = input.type === "password";
      input.type = show ? "text" : "password";
      b.setAttribute("aria-pressed", String(show));
      b.setAttribute("aria-label", show ? "Masquer le mot de passe" : "Afficher le mot de passe");
      input.focus();
    });
  }
  // Busy button: a small rolling ball while the request runs.
  function busy(form, on) {
    const b = form.querySelector('button[type="submit"]');
    if (!b) return;
    b.disabled = on;
    b.classList.toggle("fi-busy", on);
  }
  const msg = (id, text, ok) => { const el = document.getElementById(id); el.textContent = text; el.className = ok ? "fi-msg ok" : "fi-msg"; };

  function signInScreen(tab) {
    const invite = new URLSearchParams(location.search).get("invite") || "";
    tab = tab || (invite ? "request" : "login");
    const tabs = `<div class="fi-tabs" role="tablist">
      <button type="button" role="tab" aria-selected="${tab === "login"}" data-tab="login">Se connecter</button>
      <button type="button" role="tab" aria-selected="${tab === "request"}" data-tab="request">Demander un compte</button></div>`;
    const login = `<form id="fi-login" class="fi-form">
      <label>E-mail<input name="email" type="email" autocomplete="email" required></label>
      <label>Mot de passe${pass("password", "current-password")}</label>
      <button class="btn" type="submit">Se connecter</button>
      <button class="fi-link" type="button" id="fi-forgot">Mot de passe oublié</button>
      <p id="fi-m" class="fi-msg" aria-live="polite"></p></form>`;
    const request = `<form id="fi-request" class="fi-form">
      <p class="fi-note">Site privé. Il faut un code d'invitation. Le compte est ensuite validé par l'administrateur.</p>
      <label>Nom affiché<input name="name" autocomplete="name" maxlength="60" required></label>
      <label>E-mail<input name="email" type="email" autocomplete="email" required></label>
      <label>Mot de passe (10 caractères minimum)${pass("password", "new-password", 'minlength="10"')}</label>
      <label>Code d'invitation<input name="code" value="${h(invite)}" autocomplete="off" required></label>
      <button class="btn" type="submit">Envoyer la demande</button>
      <p id="fi-m" class="fi-msg" aria-live="polite"></p></form>`;
    screen(tab === "login" ? "Connexion" : "Demande de compte", tabs + (tab === "login" ? login : request));
    gate.querySelectorAll("[data-tab]").forEach((b) => b.onclick = () => signInScreen(b.dataset.tab));
    if (tab === "login") {
      document.getElementById("fi-login").onsubmit = async (e) => {
        e.preventDefault();
        const f = new FormData(e.target);
        msg("fi-m", "Connexion…", true);
        busy(e.target, true);
        celebrate = true;
        const { error } = await sb.auth.signInWithPassword({ email: f.get("email"), password: f.get("password") });
        if (error) { celebrate = false; busy(e.target, false); msg("fi-m", fr(error)); mascot.fail(); motion.shake(gate.querySelector(".fi-card")); }
      };
      document.getElementById("fi-forgot").onclick = async () => {
        const email = document.querySelector("#fi-login [name=email]").value;
        if (!email) return msg("fi-m", "Saisissez d'abord votre e-mail.");
        const { error } = await sb.auth.resetPasswordForEmail(email, { redirectTo: SITE + "/" });
        msg("fi-m", error ? fr(error) : "Si un compte existe, un lien de réinitialisation a été envoyé.", !error);
      };
    } else {
      document.getElementById("fi-request").onsubmit = async (e) => {
        e.preventDefault();
        const f = new FormData(e.target);
        msg("fi-m", "Envoi…", true);
        busy(e.target, true);
        const { data, error } = await sb.auth.signUp({
          email: f.get("email"), password: f.get("password"),
          options: { emailRedirectTo: SITE + "/",
                     data: { display_name: f.get("name"), invite_code: String(f.get("code")).trim().toUpperCase() } },
        });
        busy(e.target, false);
        if (error) return msg("fi-m", fr(error));
        if (!data.session) {
          screen("Demande envoyée", `<p>Confirmez votre adresse avec le lien envoyé par e-mail. L'administrateur doit ensuite valider votre compte.</p>
            <button class="btn" type="button" id="fi-back">Retour à la connexion</button>`);
          document.getElementById("fi-back").onclick = () => signInScreen("login");
        }
      };
    }
  }

  function newPasswordScreen() {
    screen("Nouveau mot de passe", `<form id="fi-np" class="fi-form">
      <label>Nouveau mot de passe (10 caractères minimum)${pass("password", "new-password", 'minlength="10"')}</label>
      <button class="btn" type="submit">Enregistrer</button><p id="fi-m" class="fi-msg" aria-live="polite"></p></form>`);
    document.getElementById("fi-np").onsubmit = async (e) => {
      e.preventDefault();
      const { error } = await sb.auth.updateUser({ password: new FormData(e.target).get("password") });
      if (error) return msg("fi-m", fr(error));
      onSession((await sb.auth.getSession()).data.session);
    };
  }

  const STATUS_TEXT = {
    en_attente: ["Compte en attente", "Votre demande est enregistrée. L'administrateur doit la valider avant que vous puissiez voir les données."],
    refuse: ["Demande refusée", "L'administrateur a refusé cette demande de compte."],
    suspendu: ["Compte suspendu", "Ce compte est suspendu. Contactez l'administrateur."],
  };

  // A session unused for 14 days ends: a lost phone does not stay signed in.
  const IDLE_MS = 14 * 24 * 3600 * 1000;
  const seenAt = () => { try { return Number(localStorage.getItem("fi_seen")) || 0; } catch { return 0; } };
  const markSeen = () => { try { localStorage.setItem("fi_seen", String(Date.now())); } catch { /* storage blocked */ } };

  async function onSession(session) {
    if (!session) { profile = null; return signInScreen(); }
    if (seenAt() && Date.now() - seenAt() > IDLE_MS) { await sb.auth.signOut(); return; }
    markSeen();
    const { data, error } = fromCopy
      ? { data: await readCopy("profiles", { select: PROFILE, id: `eq.${session.user.id}` }), error: null }
      : await sb.from("profiles").select(PROFILE).eq("id", session.user.id).maybeSingle();
    if (error || !data) {
      screen("Profil introuvable", `<p>${h(error?.message || "Aucun profil pour ce compte.")}</p><button class="btn" id="fi-out" type="button">Se déconnecter</button>`);
      return bindOut();
    }
    profile = data;
    if (profile.status !== "actif") {
      const [t, b] = STATUS_TEXT[profile.status] || ["Accès refusé", ""];
      screen(t, `<p>${h(b)}</p><p class="fi-note">${h(profile.email)}</p><button class="btn" id="fi-out" type="button">Se déconnecter</button>`);
      return bindOut();
    }
    // D146/D148: after a sign-in from the form, let the mascot do his bicycle kick first (2.8 s at most).
    if (celebrate) {
      celebrate = false;
      await Promise.race([mascot.win(), new Promise((ok) => setTimeout(ok, 2800))]);
    }
    if (!gate.hidden) await motion.leave(gate);
    gate.hidden = true;
    document.documentElement.classList.remove("fi-locked");
    decorate();
    release();
  }
  function bindOut() { document.getElementById("fi-out").onclick = () => sb.auth.signOut(); }

  /* ---------- Menu: hide local-only pages, add accounts and sign-out ---------- */
  function decorate() {
    document.querySelectorAll('[data-page="picks"], [data-page="admin"]').forEach((a) => a.remove());
    const foot = document.querySelector(".sidebar-foot nav .nav-group");
    if (foot && !document.getElementById("fi-account")) {
      // D125: the same line icons as the rest of the menu.
      const users = `<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8" r="4"/><path d="M2 21v-1a6 6 0 0 1 12 0v1M16 4a4 4 0 0 1 0 8M22 21v-1a6 6 0 0 0-4-5.7"/></svg>`;
      const out = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/></svg>`;
      const paste = `<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2M8 12h8M8 16h5"/></svg>`;
      if (profile.role === "superadmin") foot.insertAdjacentHTML("beforeend", `<a href="#/releve" data-page="releve">${paste}Relevé betPawa</a><a href="#/comptes" data-page="comptes">${users}Comptes</a>`);
      const sliders = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/></svg>`;
      foot.insertAdjacentHTML("beforeend", `<a href="#/choix" data-page="choix">${sliders}Mes choix</a>`);
      foot.insertAdjacentHTML("beforeend", `<a href="#" id="fi-account" title="${h(profile.email)}">${out}Se déconnecter (${h(profile.display_name || profile.email)})</a>`);
      document.getElementById("fi-account").onclick = (e) => { e.preventDefault(); sb.auth.signOut(); };
    }
  }

  /* ---------- Accounts page (super admin) ---------- */
  const STATUS_FR = { en_attente: "en attente", actif: "actif", refuse: "refusé", suspendu: "suspendu" };
  const date = (d) => d ? new Date(d).toLocaleString("fr-FR", { dateStyle: "short", timeStyle: "short" }) : "";

  async function accounts() {
    if (profile?.role !== "superadmin") return `<div class="empty"><h2>Accès réservé</h2></div>`;
    const [p, inv, log] = await Promise.all([
      sb.from("profiles").select("*").order("created_at", { ascending: false }),
      sb.from("invite_codes").select("*").order("created_at", { ascending: false }),
      sb.from("audit_log").select("*").order("at", { ascending: false }).limit(50),
    ]);
    const err = p.error || inv.error || log.error;
    if (err) throw new Error(err.message);
    const names = Object.fromEntries(p.data.map((x) => [x.id, x.display_name || x.email]));
    const actions = (u) => {
      if (u.role === "superadmin") return `<span class="small">super admin</span>`;
      const b = (s, label) => `<button class="btn fi-small" type="button" data-user="${u.id}" data-status="${s}">${label}</button>`;
      return { en_attente: b("actif", "Approuver") + b("refuse", "Refuser"), actif: b("suspendu", "Suspendre"),
               suspendu: b("actif", "Réactiver"), refuse: b("actif", "Approuver") }[u.status] || "";
    };
    const pending = p.data.filter((u) => u.status === "en_attente").length;
    const link = (c) => `${SITE}/?invite=${encodeURIComponent(c)}`;
    setTimeout(bindAccounts, 0);
    return `<h1>Comptes</h1>
      <div class="card"><h2>Demandes et comptes</h2><p class="question">${pending} demande(s) en attente.</p>
        <div class="table-wrap"><table><thead><tr><th>Nom</th><th>E-mail</th><th>Statut</th><th>Demandé le</th><th>Code</th><th></th></tr></thead><tbody>
        ${p.data.map((u) => `<tr><td>${h(u.display_name)}</td><td>${h(u.email)}</td><td>${h(STATUS_FR[u.status])}</td><td>${date(u.created_at)}</td><td>${h(u.invite_code)}</td><td class="fi-actions">${actions(u)}</td></tr>`).join("")}
        </tbody></table></div><p id="fi-am" class="fi-msg" aria-live="polite"></p></div>
      <div class="card" style="margin-top:var(--space-4, 16px)"><h2>Codes d'invitation</h2>
        <form id="fi-inv" class="controls">
          <label>Pour qui (note)<input name="note" maxlength="80"></label>
          <label>Utilisations<input name="uses" type="number" min="1" max="50" value="1"></label>
          <label>Valable (jours)<input name="days" type="number" min="1" max="60" value="7"></label>
          <button class="btn" type="submit">Créer un code</button></form>
        <p id="fi-new" class="fi-msg ok" aria-live="polite"></p>
        <div class="table-wrap"><table><thead><tr><th>Code</th><th>Note</th><th>Utilisé</th><th>Expire le</th><th>Lien</th><th></th></tr></thead><tbody>
        ${inv.data.map((c) => `<tr><td><code>${h(c.code)}</code></td><td>${h(c.note)}</td><td>${c.uses}/${c.max_uses}</td><td>${date(c.expires_at)}</td>
          <td><button class="btn fi-small" type="button" data-copy="${h(link(c.code))}">Copier le lien</button></td>
          <td><button class="btn fi-small" type="button" data-del="${h(c.code)}">Supprimer</button></td></tr>`).join("") || `<tr><td colspan="6" class="muted">Aucun code.</td></tr>`}
        </tbody></table></div></div>
      <div class="card" style="margin-top:var(--space-4, 16px)"><h2>Journal</h2>
        <div class="table-wrap"><table><thead><tr><th>Date</th><th>Par</th><th>Action</th><th>Compte</th><th>Détail</th></tr></thead><tbody>
        ${log.data.map((l) => `<tr><td>${date(l.at)}</td><td>${h(names[l.actor] || "")}</td><td>${h(l.action)}</td><td>${h(names[l.target] || "")}</td><td><code>${h(JSON.stringify(l.detail || {}))}</code></td></tr>`).join("")}
        </tbody></table></div></div>`;
  }

  function bindAccounts() {
    const reload = () => window.dispatchEvent(new HashChangeEvent("hashchange"));
    document.querySelectorAll("[data-status]").forEach((b) => b.onclick = async () => {
      b.disabled = true;
      const { error } = await sb.rpc("set_account_status", { p_user: b.dataset.user, p_status: b.dataset.status });
      if (error) { b.disabled = false; return msg("fi-am", fr(error)); }
      reload();
    });
    document.querySelectorAll("[data-del]").forEach((b) => b.onclick = async () => {
      if (!confirm(`Supprimer le code ${b.dataset.del} ?`)) return;
      const { error } = await sb.from("invite_codes").delete().eq("code", b.dataset.del);
      if (error) return msg("fi-am", fr(error));
      reload();
    });
    document.querySelectorAll("[data-copy]").forEach((b) => b.onclick = async () => {
      try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = "Copié"; } catch { prompt("Lien à copier :", b.dataset.copy); }
    });
    const form = document.getElementById("fi-inv");
    if (form) form.onsubmit = async (e) => {
      e.preventDefault();
      const f = new FormData(e.target);
      const { data, error } = await sb.rpc("create_invite", { p_note: f.get("note") || null, p_max_uses: Number(f.get("uses")), p_days: Number(f.get("days")) });
      if (error) return msg("fi-new", fr(error));
      msg("fi-new", `Code créé : ${data}. Lien : ${SITE}/?invite=${data}`, true);
      setTimeout(reload, 2500);
    };
  }

  /* ---------- betPawa page pasted by hand (D135, super admin) ---------- */
  const MARKET_FR = { "1X2": "1X2 (victoire, nul, victoire)", DC: "Double chance", "1UP": "1UP", "2UP": "2UP",
    BTTS: "Les deux marquent", "OU1.5": "Plus/moins 1,5 but", "OU2.5": "Plus/moins 2,5 buts", "OU3.5": "Plus/moins 3,5 buts",
    FG: "Premier but" };
  const SEL_FR = { H: "1", D: "X", A: "2", Y: "Oui", N: "Non", O: "Plus", U: "Moins" };
  let pasted = null;

  async function releve() {
    if (profile?.role !== "superadmin") return `<div class="empty"><h2>Accès réservé</h2></div>`;
    const { data, error } = await sb.from("betpawa_pastes").select("id, created_at, market, n_rows, imported_at, import_note")
      .order("created_at", { ascending: false }).limit(20);
    if (error) throw new Error(error.message);
    setTimeout(bindReleve, 0);
    const state = (p) => !p.imported_at ? "en attente du calcul de demain matin"
      : `${p.import_note?.matched ?? 0} cote(s) reliée(s) à un match, ${p.import_note?.unmatched ?? 0} non reconnue(s)`;
    return `<h1>Relevé betPawa</h1>
      <div class="card"><h2>Coller une page betPawa</h2>
        <p class="question">Sur betPawa, ouvre la liste des matchs avec le marché voulu. Sélectionne tout le texte de la page (Ctrl+A ou « Tout sélectionner »), copie-le, puis colle-le ici. Le site ne va jamais lire betPawa lui-même.</p>
        <form id="fi-bp" class="controls" style="flex-direction:column;align-items:stretch">
          <label>Marché affiché sur la page<select name="market">${Object.entries(MARKET_FR).map(([k, v]) => `<option value="${k}">${h(v)}</option>`).join("")}</select></label>
          <label>Texte de la page<textarea name="text" rows="10" maxlength="200000" required style="width:100%;font:inherit"></textarea></label>
          <div><button class="btn" type="submit">Lire les cotes</button></div></form>
        <p id="fi-bpm" class="fi-msg" aria-live="polite"></p>
        <div id="fi-bpv"></div></div>
      <div class="card" style="margin-top:var(--space-4, 16px)"><h2>Derniers relevés</h2>
        <div class="table-wrap"><table><thead><tr><th>Date</th><th>Marché</th><th class="num">Cotes</th><th>État</th><th></th></tr></thead><tbody>
        ${data.map((p) => `<tr><td>${date(p.created_at)}</td><td>${h(MARKET_FR[p.market] || p.market)}</td><td class="num">${p.n_rows}</td><td>${h(state(p))}</td>
          <td><button class="btn fi-small" type="button" data-bpdel="${p.id}">Supprimer</button></td></tr>`).join("") || `<tr><td colspan="5" class="muted">Aucun relevé.</td></tr>`}
        </tbody></table></div>
        <p class="legend-note">Chaque matin, le calcul relie les cotes aux matchs du site. Un nom d'équipe non reconnu est signalé ici ; ses cotes ne sont pas utilisées.</p></div>`;
  }

  function bindReleve() {
    const reload = () => window.dispatchEvent(new HashChangeEvent("hashchange"));
    const form = document.getElementById("fi-bp");
    if (!form) return;
    form.onsubmit = (e) => {
      e.preventDefault();
      const f = new FormData(form);
      const text = String(f.get("text") || ""), market = String(f.get("market"));
      let res;
      try { res = window.fiBetpawa.parse(text, market); } catch (err) { return msg("fi-bpm", err.message); }
      pasted = { text, market, rows: res.rows };
      const view = document.getElementById("fi-bpv");
      if (!res.rows.length) {
        view.innerHTML = "";
        return msg("fi-bpm", "Aucune cote reconnue. Vérifie le marché choisi, ou envoie-moi le texte collé pour que j'adapte la lecture.");
      }
      const matches = new Set(res.rows.map((r) => `${r.home}|${r.away}`)).size;
      msg("fi-bpm", `${res.rows.length} cote(s) lue(s) sur ${matches} match(s). Vérifie le tableau, puis enregistre.`
        + (res.skipped.length ? ` Lignes ignorées : ${res.skipped.slice(0, 5).join(" ; ")}.` : ""), true);
      view.innerHTML = `<div class="table-wrap"><table><thead><tr><th>Jour</th><th>Heure</th><th>Match</th><th>Choix</th><th class="num">Cote</th></tr></thead><tbody>
        ${res.rows.map((r) => `<tr><td>${h(r.date.slice(8, 10) + "/" + r.date.slice(5, 7))}</td><td>${h(r.time || "")}</td><td>${h(r.home)} – ${h(r.away)}</td><td>${h(SEL_FR[r.selection] || r.selection)}</td><td class="num">${r.price.toFixed(2)}</td></tr>`).join("")}
        </tbody></table></div><button class="btn" type="button" id="fi-bpsave">Enregistrer ces cotes</button>`;
      document.getElementById("fi-bpsave").onclick = async (ev) => {
        ev.target.disabled = true;
        const { error } = await sb.rpc("save_betpawa_paste", { p_market: pasted.market, p_text: pasted.text, p_rows: pasted.rows });
        if (error) { ev.target.disabled = false; return msg("fi-bpm", fr(error)); }
        msg("fi-bpm", "Enregistré. Les cotes seront reliées aux matchs au calcul de demain matin.", true);
        setTimeout(reload, 1500);
      };
    };
    document.querySelectorAll("[data-bpdel]").forEach((b) => b.onclick = async () => {
      if (!confirm("Supprimer ce relevé ?")) return;
      const { error } = await sb.from("betpawa_pastes").delete().eq("id", b.dataset.bpdel);
      if (error) return msg("fi-bpm", fr(error));
      reload();
    });
  }


  /* ---------- D144: each account's own choices (teams, market, background) ---------- */
  let prefs; // undefined: not read yet or unreadable; null: no choices saved yet
  window.fiLoadPrefs = async () => {
    if (!profile) return undefined;
    if (fromCopy) {
      const copy = await readCopy("user_prefs", { select: "prefs", user_id: `eq.${profile.id}` });
      prefs = copy ? copy.prefs : undefined;
      return prefs;
    }
    const { data, error } = await sb.from("user_prefs").select("prefs").eq("user_id", profile.id).maybeSingle();
    if (error) return undefined;
    prefs = data ? data.prefs : null;
    return prefs;
  };
  // A partial save (the background button) only updates choices already saved.
  window.fiSavePrefs = async (part, whole = false) => {
    if (!profile || fromCopy || (!whole && !prefs)) return false;
    const next = whole ? part : { ...prefs, ...part };
    const { error } = await sb.from("user_prefs").upsert({ user_id: profile.id, prefs: next, updated_at: new Date().toISOString() });
    if (error) throw new Error(error.message);
    prefs = next;
    return true;
  };

  const MARKETS = { fg: "Premier but et 1UP", btts: "Les deux équipes marquent" };
  const THEME_OPTS = [["graphite", "Gris-noir", "Sombre, gris neutre (par défaut)"], ["dark", "Nuit verte", "Sombre, nuances de vert"], ["light", "Clair", "Crème et vert, pour le jour"]];
  let draft = null;

  async function choix() {
    const first = new URLSearchParams(location.hash.split("?")[1] || "").get("first") === "1";
    const comps = (await window.fiGet("/competitions")).filter((c) => c.is_target && c.type === "league");
    const lists = await Promise.all(comps.map((c) => window.fiGet(`/teams?competition=${c.code}`).catch(() => [])));
    const base = prefs || window.fiCommonSettings?.() || { followed: {}, markets: {} };
    draft = { followed: { ...(base.followed || {}) }, markets: { ...(base.markets || {}) }, theme: window.fiThemeNow?.() || "graphite" };
    const leagues = comps.map((c, i) => {
      const f = draft.followed[c.code];
      const names = [...new Set([...lists[i].map((t) => t.name), ...(Array.isArray(f) ? f : [])])].sort((a, b) => a.localeCompare(b, "fr"));
      const all = f === "*";
      const chips = names.map((n) => `<button type="button" class="team-chip" data-team="${h(n)}" data-c="${c.code}" aria-pressed="${Array.isArray(f) && f.includes(n)}">${h(n)}</button>`).join("");
      return { c, f, all, chips, names };
    });
    const steps = [
      `<section class="prefs-step" data-step="0"><h2>Tes championnats</h2><p class="muted">Coche ceux que tu suis. Tu pourras changer plus tard dans « Mes choix ».</p>
        ${leagues.map((l) => `<div class="league-pick"><label><input type="checkbox" data-league="${l.c.code}" ${l.f ? "checked" : ""}> ${h(l.c.name)}</label></div>`).join("")}</section>`,
      `<section class="prefs-step" data-step="1"><h2>Tes équipes</h2><p class="muted">Pour chaque championnat suivi : toutes les équipes, ou seulement celles que tu touches.</p>
        ${leagues.map((l) => `<div class="league-pick" data-box="${l.c.code}" ${l.f ? "" : "hidden"}><label>${h(l.c.name)}</label>
          <div class="prefs-row"><label><input type="radio" name="all-${l.c.code}" value="all" ${l.all || !l.f ? "checked" : ""}> Toutes les équipes</label>
          <label><input type="radio" name="all-${l.c.code}" value="some" ${Array.isArray(l.f) ? "checked" : ""}> Seulement certaines</label></div>
          <div class="team-chips" data-chips="${l.c.code}" ${Array.isArray(l.f) ? "" : "hidden"}>${l.chips || '<span class="muted">Liste des équipes indisponible.</span>'}</div></div>`).join("")}</section>`,
      `<section class="prefs-step" data-step="2"><h2>Ton pari préféré</h2><p class="muted">Le site met en avant ce pari sur les matchs de tes équipes.</p>
        ${leagues.map((l) => `<div class="league-pick" data-box="${l.c.code}" ${l.f ? "" : "hidden"}><label>${h(l.c.name)}</label><div class="prefs-row">
          ${Object.entries(MARKETS).map(([k, v]) => `<label><input type="radio" name="mk-${l.c.code}" value="${k}" ${(draft.markets[l.c.code] || "fg") === k ? "checked" : ""}> ${v}</label>`).join("")}</div></div>`).join("")}
        <h2 style="margin-top:20px">Fond d'écran</h2><div class="prefs-themes">
        ${THEME_OPTS.map(([k, n, d]) => `<button type="button" class="theme-opt" data-theme-opt="${k}" aria-pressed="${draft.theme === k}"><i class="sw-${k}"></i><span><b>${n}</b><br><span class="muted">${d}</span></span></button>`).join("")}</div></section>`,
    ];
    setTimeout(() => { bindChoix(first); if (first) mascot.start(); }, 0);
    return `<div class="page-head"><h1>${first ? "Bienvenue" : "Mes choix"}</h1>
      <p class="muted">${first ? "Trois questions pour régler le site sur tes championnats et tes équipes." : "Tes championnats, tes équipes, ton pari préféré et le fond d'écran. Ces choix suivent ton compte sur tous tes appareils."}</p></div>
      ${first ? `<div class="fi-hero fi-studio"><i class="fi-spot" aria-hidden="true"></i><canvas class="fi-player" aria-hidden="true"></canvas></div>` : ""}
      <div class="card">${first ? '<div class="prefs-dots"><i class="on"></i><i></i><i></i></div>' : ""}${steps.join("")}
      <div class="prefs-actions">${first ? '<button class="btn ghost" type="button" id="fi-prev" hidden>Retour</button><button class="btn" type="button" id="fi-next">Suivant</button>' : ""}
      <button class="btn" type="button" id="fi-save" ${first ? "hidden" : ""}>${first ? "Enregistrer et commencer" : "Enregistrer"}</button></div>
      <p id="fi-pm" class="fi-msg" aria-live="polite"></p>
      <p class="legend-note">Les tickets restent fabriqués sur la liste commune du site : tes choix changent la vue « Mes équipes », les pages et les paris mis en avant.</p></div>`;
  }

  function bindChoix(first) {
    const root = document.getElementById("app");
    // A page replaced before this ran (two quick navigations) has no buttons left to bind.
    if (!root || !draft || !document.getElementById("fi-save")) return;
    const q = (s) => root.querySelectorAll(s);
    let step = 0;
    const show = () => {
      if (!first) return;
      q(".prefs-step").forEach((el) => { el.hidden = Number(el.dataset.step) !== step; });
      q(".prefs-dots i").forEach((el, i) => el.classList.toggle("on", i <= step));
      document.getElementById("fi-prev").hidden = step === 0;
      document.getElementById("fi-next").hidden = step === 2;
      document.getElementById("fi-save").hidden = step !== 2;
      window.scrollTo(0, 0);
    };
    q("[data-league]").forEach((cb) => cb.onchange = () => {
      const c = cb.dataset.league;
      if (cb.checked) draft.followed[c] = draft.followed[c] || "*"; else delete draft.followed[c];
      q(`[data-box="${c}"]`).forEach((b) => { b.hidden = !cb.checked; });
    });
    q('input[type="radio"][name^="all-"]').forEach((r) => r.onchange = () => {
      const c = r.name.slice(4);
      const some = r.value === "some" && r.checked;
      root.querySelector(`[data-chips="${c}"]`).hidden = !some;
      draft.followed[c] = some ? [...root.querySelectorAll(`[data-chips="${c}"] [aria-pressed="true"]`)].map((b) => b.dataset.team) : "*";
    });
    q(".team-chip").forEach((b) => b.onclick = () => {
      b.setAttribute("aria-pressed", String(b.getAttribute("aria-pressed") !== "true"));
      const c = b.dataset.c;
      draft.followed[c] = [...root.querySelectorAll(`[data-chips="${c}"] [aria-pressed="true"]`)].map((x) => x.dataset.team);
    });
    q('input[type="radio"][name^="mk-"]').forEach((r) => r.onchange = () => { if (r.checked) draft.markets[r.name.slice(3)] = r.value; });
    q("[data-theme-opt]").forEach((b) => b.onclick = () => {
      draft.theme = b.dataset.themeOpt;
      q("[data-theme-opt]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
      window.fiSetTheme?.(draft.theme);
    });
    const check = () => {
      const empty = Object.entries(draft.followed).find(([, t]) => Array.isArray(t) && !t.length);
      if (!Object.keys(draft.followed).length) return "Choisis au moins un championnat.";
      if (empty) return "Choisis au moins une équipe, ou « Toutes les équipes », pour chaque championnat coché.";
      return "";
    };
    if (first) {
      document.getElementById("fi-next").onclick = () => {
        const err = step === 0 && !Object.keys(draft.followed).length ? "Choisis au moins un championnat." : step === 1 ? check() : "";
        if (err) return msg("fi-pm", err);
        msg("fi-pm", "", true);
        step += 1; show();
      };
      document.getElementById("fi-prev").onclick = () => { step -= 1; show(); };
    }
    document.getElementById("fi-save").onclick = async (e) => {
      const err = check();
      if (err) return msg("fi-pm", err);
      const markets = Object.fromEntries(Object.keys(draft.followed).map((c) => [c, draft.markets[c] || "fg"]));
      const next = { followed: draft.followed, markets, theme: draft.theme };
      e.target.disabled = true;
      try {
        await window.fiSavePrefs(next, true);
      } catch (ex) { e.target.disabled = false; return msg("fi-pm", `Enregistrement impossible : ${ex.message}`); }
      window.fiApplyPrefs?.(next);
      msg("fi-pm", "Enregistré.", true);
      setTimeout(() => { location.hash = first ? "#/" : "#/choix"; if (!first) e.target.disabled = false; }, first ? 400 : 900);
    };
    show();
  }

  window.fiPages = { comptes: accounts, releve, choix };
  window.fiCrumbs = { comptes: "Comptes", releve: "Relevé betPawa", choix: "Mes choix" };

  /* ---------- Installable app and offline copy (D127) ---------- */
  const pill = document.createElement("div");
  pill.id = "fi-offline";
  pill.setAttribute("role", "status");
  document.body.appendChild(pill);
  // state: "fresh" (hide), "offline" or "slow" (the page shows the last stored copy).
  const setPill = (state) => {
    pill.textContent = state === "slow" ? "Réseau lent : dernière copie enregistrée" : "Hors connexion : dernière copie enregistrée";
    pill.hidden = state === "fresh";
  };
  setPill(navigator.onLine ? "fresh" : "offline");
  window.addEventListener("online", () => setPill("fresh"));
  window.addEventListener("offline", () => setPill("offline"));
  if ("serviceWorker" in navigator) {
    // A phone can have a network but no internet: sw.js says when it answered with a stored copy.
    navigator.serviceWorker.addEventListener("message", (e) => { if (e.data?.fi) setPill(e.data.fi); });
    navigator.serviceWorker.startMessages();
    /* D150: an installed app is often resumed, not reopened, so it never saw a new version.
       Check for one each time the app comes back to the screen (at most every 10 minutes),
       and reload once when the new version takes over, unless the user is typing. */
    const hadWorker = !!navigator.serviceWorker.controller;
    let reloaded = false, pending = false, checked = 0;
    const typing = () => /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement?.tagName || "");
    const reload = () => { if (reloaded) return; if (typing()) { pending = true; return; } reloaded = true; location.reload(); };
    navigator.serviceWorker.addEventListener("controllerchange", () => { if (hadWorker) reload(); });
    window.addEventListener("load", () => navigator.serviceWorker.register("sw.js", { updateViaCache: "none" }).then((reg) => {
      document.addEventListener("visibilitychange", () => {
        if (document.visibilityState !== "visible") return;
        if (pending) return reload();
        if (Date.now() - checked > 10 * 60 * 1000) { checked = Date.now(); reg.update().catch(() => {}); }
      });
    }).catch(() => {}));
  }
  // Offline, an expired token cannot be refreshed: Supabase keeps it, but retries for about
  // 25 seconds before it answers. The stored copy is enough to show the last data.
  const storedSession = () => {
    try {
      const s = JSON.parse(localStorage.getItem(`sb-${new URL(cfg.supabaseUrl).hostname.split(".")[0]}-auth-token`));
      return s?.user ? s : null;
    } catch { return null; }
  };
  const clearOffline = async () => {
    try { if ("caches" in window) await caches.delete("fi-data-v2"); } catch { /* storage blocked */ }
  };

  /* ---------- Start ---------- */
  sb.auth.onAuthStateChange((event, session) => {
    if (event === "PASSWORD_RECOVERY") return newPasswordScreen();
    // A full load of the home page: changing only the hash would first re-render the current page.
    if (event === "SIGNED_OUT") { clearOffline().finally(() => location.replace(location.pathname)); return; }
    if (event === "SIGNED_IN" && !profile) setTimeout(() => onSession(session), 0);
    if (session && (event === "SIGNED_IN" || event === "TOKEN_REFRESHED")) fromCopy = false;  // back online
  });
  let answered = false;
  const startFromCopy = async () => {
    const s = storedSession();
    if (!s || profile || fromCopy) return false;
    // Only with a stored copy: a first visit on a slow network waits for the real answer.
    if (!(await readCopy("profiles", { select: PROFILE, id: `eq.${s.user.id}` }).catch(() => null))) return false;
    if (answered || profile || fromCopy) return false;
    fromCopy = true;
    setPill("offline");
    onSession(s);
    return true;
  };
  // No answer after 3 seconds: start from the stored copy (the answer still counts if it comes).
  const wait = setTimeout(startFromCopy, 3000);
  sb.auth.getSession().then(async ({ data, error }) => {
    clearTimeout(wait);
    answered = true;
    if (/type=recovery/.test(location.hash)) return;
    if (data.session) { fromCopy = false; if (!profile) onSession(data.session); return; }
    if (fromCopy && error?.name === "AuthRetryableFetchError") return;  // still offline: keep the copy
    answered = false;
    if (error?.name === "AuthRetryableFetchError" && await startFromCopy()) return;
    answered = true;
    onSession(null);
  });
})();
