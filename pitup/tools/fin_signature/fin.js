// PitUp video ending: the animated signature logo. Use it at the end of EVERY PitUp video (owner's rule, 13 Dec).
// Order: the P appears, the arrow slides up its stem and enters the P, then "PitUp", the tagline,
// pi-tup.com and the two store badges ("Disponible sur App Store / Google Play").
// Never replace it with a logo that appears in one block.
//
// Usage in a HyperFrames page (1080 x 1920, GSAP loaded, timeline `tl`):
//   <script src="fin.js"></script>
//   PitUpFin.mount(document.getElementById("root"), { assets: "assets/fin" });
//   const end = PitUpFin.add(tl, 18.4);   // t0 = start of the ending; returns the time the card is complete
// Parts in assets/fin: run `python3 pitup/tools/fin_signature/logo_split2.py pitup/shared-assets/icon_white.png <dir>`,
// then copy logo_word_white.png and logo_tag_white.png from pitup/shared-assets into the same folder.
// Sound: a soft breath when the arrow leaves (t0 + 0.5), a soft pop when it locks (t0 + 1.35).
(function () {
  const STORE_APPLE = '<svg viewBox="0 0 24 24"><path fill="#fff" d="M16.4 1.4c0 1.1-.5 2.3-1.2 3.1-.7.9-2 1.6-3 1.6-.1 0-.2 0-.3-.1 0-.1 0-.2 0-.4 0-1.1.6-2.3 1.2-3 .8-.9 2.1-1.6 3.2-1.7.1.2.1.3.1.5zm4.6 15.7c0 .1-.5 1.6-1.5 3.1-.9 1.3-1.9 2.7-3.4 2.7s-1.9-.9-3.6-.9c-1.7 0-2.3.9-3.7.9-1.4 0-2.3-1.3-3.4-2.8C4.1 18.3 3 15.5 3 12.8c0-4.3 2.8-6.5 5.6-6.5 1.4 0 2.7.9 3.6.9.9 0 2.2-1 3.9-1 .6 0 2.9.1 4.4 2.2-.1.1-2.4 1.4-2.4 4.2 0 3.3 2.9 4.4 2.9 4.5z"/></svg>';
  const STORE_PLAY = '<svg viewBox="0 0 24 24"><path fill="#00d7fe" d="M3.6 1.8 13.6 12 3.6 22.2c-.4-.2-.6-.6-.6-1.1V2.9c0-.5.2-.9.6-1.1z"/><path fill="#00f076" d="M3.6 1.8 16.9 9.4 13.6 12z"/><path fill="#f8384b" d="M3.6 22.2 13.6 12l3.3 2.6z"/><path fill="#fdbd00" d="M16.9 9.4 21 11.7c.5.3.5.9 0 1.2l-4.1 1.7-3.3-2.6z"/></svg>';
  const CSS = `
#pfE{position:absolute;inset:0;z-index:50;opacity:0;background:var(--pf-bg,#1f88c9);overflow:hidden}
#pfCv{position:absolute;left:124px;top:640px;width:1500px;height:1900px;transform-origin:0 0;transform:scale(0.4)}
#pfCv img,#pfCv .m{position:absolute;left:0;top:0;width:1500px;height:1900px}
#pfMo{-webkit-mask-image:url(A/mask_out.png);mask-image:url(A/mask_out.png);-webkit-mask-size:100% 100%;mask-size:100% 100%}
#pfPs{-webkit-mask-image:url(A/arrow_white.png),linear-gradient(#000,#000);-webkit-mask-size:1500px 1900px,100% 100%;-webkit-mask-repeat:no-repeat;-webkit-mask-position:0px 0px,0 0;-webkit-mask-composite:xor;mask-composite:exclude}
#pfFin{opacity:0}
#pfWord{position:absolute;left:50%;top:1010px;width:470px;margin-left:-235px;opacity:0}
#pfTag{position:absolute;left:50%;top:1210px;width:520px;margin-left:-260px;opacity:0}
#pfUrl{position:absolute;left:0;right:0;top:1300px;text-align:center;color:#fff;font:600 40px Poppins,sans-serif;opacity:0}
#pfAv{position:absolute;left:0;right:0;top:1410px;text-align:center;color:#fff;font:500 34px Poppins,sans-serif;opacity:0}
#pfSt{position:absolute;left:0;right:0;top:1480px;display:flex;justify-content:center;gap:24px}
#pfSt .bdg{display:flex;align-items:center;gap:14px;height:96px;padding:0 28px 0 20px;border-radius:18px;background:#000;border:2px solid #a6a6a6;color:#fff;font-family:Poppins,sans-serif;opacity:0}
#pfSt svg{width:52px;height:52px;display:block}
#pfSt span{display:flex;flex-direction:column;line-height:1}
#pfSt small{font-weight:600;font-size:20px;letter-spacing:.5px}
#pfSt b{font-weight:600;font-size:38px;letter-spacing:-.5px;margin-top:4px;white-space:nowrap}`;

  function mount(root, opts) {
    const A = (opts && opts.assets) || "assets/fin";
    const st = document.createElement("style");
    st.textContent = CSS.replace(/url\(A\//g, "url(" + A + "/");
    document.head.appendChild(st);
    const e = document.createElement("div");
    e.id = "pfE";
    if (opts && opts.bg) e.style.setProperty("--pf-bg", opts.bg);
    e.innerHTML =
      '<div id="pfCv"><img id="pfPs" src="' + A + '/p_solid.png" alt=""><div class="m" id="pfMo"><img id="pfAw" src="' + A + '/arrow_white.png" alt=""></div>' +
      '<img id="pfFin" src="' + A + '/icon_final.png" alt=""></div>' +
      '<img id="pfWord" src="' + A + '/logo_word_white.png" alt=""><img id="pfTag" src="' + A + '/logo_tag_white.png" alt="">' +
      '<div id="pfUrl">pi-tup.com</div><div id="pfAv">Disponible sur</div>' +
      '<div id="pfSt"><div class="bdg">' + STORE_APPLE + '<span><small>Télécharger dans</small><b>App Store</b></span></div>' +
      '<div class="bdg">' + STORE_PLAY + '<span><small>Disponible sur</small><b>Google Play</b></span></div></div>';
    root.appendChild(e);
  }

  // Adds the ending to the timeline at t0. Returns the time the card is complete (hold it ~1.5 s after).
  function add(tl, t0) {
    const ps = document.getElementById("pfPs"), aw = document.getElementById("pfAw");
    const dx = -0.496 * 1150, dy = 0.868 * 1150, o = { x: dx, y: dy }, ARR = t0 + 0.5;
    const put = () => { aw.style.transform = "translate(" + o.x + "px," + o.y + "px)"; ps.style.webkitMaskPosition = o.x + "px " + o.y + "px, 0px 0px"; };
    tl.fromTo("#pfE", { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "power2.out" }, t0);
    tl.set(o, { x: dx, y: dy, onUpdate: put }, t0);
    tl.set("#pfAw", { opacity: 0 }, t0); tl.set("#pfFin", { opacity: 0 }, t0);
    tl.fromTo("#pfPs", { scale: 0.8, opacity: 0, transformOrigin: "1040px 450px" }, { scale: 1, opacity: 1, duration: 0.5, ease: "expo.out" }, t0 + 0.1);
    tl.set("#pfAw", { opacity: 1 }, ARR);
    tl.fromTo(o, { x: dx, y: dy }, { x: 0, y: 0, duration: 0.85, ease: "power3.out", onUpdate: put }, ARR);
    tl.set("#pfFin", { opacity: 1 }, ARR + 0.85);           // the finished icon hides the seam between the two masks
    tl.set("#pfPs, #pfMo", { opacity: 0 }, ARR + 0.86);
    tl.to("#pfCv", { y: -170, duration: 0.6, ease: "power3.inOut" }, ARR + 0.75);
    tl.fromTo("#pfWord", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.55, ease: "expo.out" }, ARR + 0.9);
    tl.fromTo("#pfTag", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }, ARR + 1.1);
    tl.fromTo("#pfUrl", { opacity: 0 }, { opacity: 0.9, duration: 0.5 }, ARR + 1.3);
    tl.fromTo("#pfAv", { opacity: 0 }, { opacity: 0.85, duration: 0.4 }, ARR + 1.4);
    tl.fromTo("#pfSt .bdg", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.35, stagger: 0.15, ease: "back.out(2)" }, ARR + 1.5);
    return ARR + 2.0;
  }

  window.PitUpFin = { mount, add };
})();
