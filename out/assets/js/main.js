/* EBZ Energie  globales Verhalten. Vanilla JS, keine Abhaengigkeiten. */
(function(){
  "use strict";

  /* Mobile-Navigation */
  var toggle = document.querySelector(".nav-toggle");
  var body = document.body;
  if(toggle){
    toggle.addEventListener("click", function(){
      var open = body.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.querySelectorAll(".nav a").forEach(function(link){
      link.addEventListener("click", function(){ body.classList.remove("nav-open"); });
    });
  }

  /* Reveal + Balken/Hub-Animation beim Scrollen */
  var revealEls = document.querySelectorAll(".eg-reveal");
  if("IntersectionObserver" in window && revealEls.length){
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        if(e.isIntersecting){ e.target.classList.add("eg-inview"); io.unobserve(e.target); }
      });
    }, {threshold:.16, rootMargin:"0px 0px -8% 0px"});
    revealEls.forEach(function(el){ io.observe(el); });
  } else {
    revealEls.forEach(function(el){ el.classList.add("eg-inview"); });
  }

  /* KPI-Zahlen hochzaehlen (nur wenn data-count gesetzt) */
  var counters = document.querySelectorAll("[data-count]");
  if("IntersectionObserver" in window && counters.length){
    var co = new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        if(!e.isIntersecting) return;
        var el = e.target, target = parseFloat(el.getAttribute("data-count")),
            suffix = el.getAttribute("data-suffix") || "", dur = 1200, t0 = null;
        function step(ts){
          if(!t0) t0 = ts;
          var p = Math.min((ts - t0)/dur, 1);
          var val = Math.round(target * (0.5 - Math.cos(Math.PI*p)/2));
          el.textContent = val.toLocaleString("de-AT") + suffix;
          if(p < 1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step); co.unobserve(el);
      });
    }, {threshold:.5});
    counters.forEach(function(el){ co.observe(el); });
  }

  /* Reviews-Slider: Pfeile, Autoplay (Pause bei Hover), reduced-motion-sicher */
  document.querySelectorAll(".rev-slider").forEach(function(s){
    var track = s.querySelector(".rev-track");
    if(!track) return;
    var nav = s.querySelector(".rev-nav");
    function scrollable(){ return track.scrollWidth - track.clientWidth > 4; }
    function step(){
      var card = track.querySelector(".rev-card");
      return card ? card.offsetWidth + 22 : track.clientWidth;
    }
    // Nav nur zeigen, wenn es etwas zu scrollen gibt
    function syncNav(){ if(nav) nav.style.display = scrollable() ? "flex" : "none"; }
    syncNav();
    window.addEventListener("resize", syncNav);

    var prev = s.querySelector(".rev-prev"), next = s.querySelector(".rev-next");
    if(prev) prev.addEventListener("click", function(){ track.scrollBy({left:-step(),behavior:"smooth"}); });
    if(next) next.addEventListener("click", function(){ track.scrollBy({left:step(),behavior:"smooth"}); });

    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if(!reduce){
      var timer = null;
      function start(){ if(!timer && scrollable()) timer = setInterval(tick, 5000); }
      function stop(){ if(timer){ clearInterval(timer); timer = null; } }
      function tick(){
        if(document.hidden || !scrollable()) return;
        if(track.scrollLeft + track.clientWidth >= track.scrollWidth - 4){
          track.scrollTo({left:0, behavior:"smooth"});
        } else {
          track.scrollBy({left:step(), behavior:"smooth"});
        }
      }
      start();
      s.addEventListener("mouseenter", stop);
      s.addEventListener("mouseleave", start);
    }
  });

  /* Sticky Mobile-CTA erst nach dem Hero zeigen */
  // Ratgeber-Hub: Live-Filter ueber Titel, Beschreibung und Cluster
  var rgInput = document.querySelector(".rg-search input");
  var rgRoot = document.querySelector(".rg-root");
  if(rgInput && rgRoot){
    var cards = Array.prototype.slice.call(rgRoot.querySelectorAll(".rg-card"));
    var sections = Array.prototype.slice.call(rgRoot.querySelectorAll(".rg-section"));
    var norm = function(s){ return (s || "").toLowerCase().replace(/ä/g,"ae").replace(/ö/g,"oe").replace(/ü/g,"ue").replace(/ß/g,"ss"); };
    cards.forEach(function(c){ c.dataset.q = norm(c.textContent); });
    var apply = function(){
      var q = norm(rgInput.value.trim());
      if(!q){ rgRoot.classList.remove("rg-filtering","rg-nothing"); cards.forEach(function(c){ c.classList.remove("is-hidden"); }); sections.forEach(function(s){ s.classList.remove("is-empty"); }); return; }
      rgRoot.classList.add("rg-filtering");
      var words = q.split(/\s+/), any = false;
      cards.forEach(function(c){
        var hit = words.every(function(w){ return c.dataset.q.indexOf(w) !== -1; });
        c.classList.toggle("is-hidden", !hit); if(hit) any = true;
      });
      sections.forEach(function(s){ s.classList.toggle("is-empty", !s.querySelector(".rg-card:not(.is-hidden)")); });
      rgRoot.classList.toggle("rg-nothing", !any);
    };
    rgInput.addEventListener("input", apply);
  }

  // Rechner-Ergebnis ins Kontaktformular uebernehmen (?anliegen=...)
  try {
    var pre = new URLSearchParams(location.search).get("anliegen");
    var msgEl = document.querySelector("form.js-contact [name=msg]");
    if(pre && msgEl && !msgEl.value){ msgEl.value = pre + "\n\n"; }
  } catch(e){}

  // Klick auf "Jetzt anmelden" (EBZ-Energiegemeinschaft, externe Plattform): Google-Ads-Ereignis nur mit Einwilligung.
  // Fuer eine eigene Conversion-Aktion window.EBZ_EG_CONVERSION (send_to) setzen, sonst nur Ereignis "eg_anmeldung".
  document.addEventListener("click", function(e){
    var l = e.target.closest ? e.target.closest('a[data-track="eg-anmeldung"]') : null;
    if(!l) return;
    var ok = false; try { ok = localStorage.getItem("ebz_consent") === "granted"; } catch(err){}
    if(!ok || typeof gtag !== "function") return;
    gtag("event", "eg_anmeldung", {link_url: l.href, page_path: location.pathname});
    if(window.EBZ_EG_CONVERSION){ gtag("event", "conversion", {send_to: window.EBZ_EG_CONVERSION}); }
  });

  // Cookie-Banner + Google Ads (Consent Mode v2, Basis-Modus: gtag.js laedt erst nach Zustimmung)
  (function(){
    var box = document.getElementById("cookie"), KEY = "ebz_consent", loaded = false;
    function get(){ try { return localStorage.getItem(KEY); } catch(e){ return null; } }
    function put(v){ try { localStorage.setItem(KEY, v); } catch(e){} }
    function loadAds(){
      if(loaded || !window.EBZ_ADS_ID) return; loaded = true;
      var s = document.createElement("script"); s.async = true;
      s.src = "https://www.googletagmanager.com/gtag/js?id=" + window.EBZ_ADS_ID;
      document.head.appendChild(s);
    }
    function apply(v){
      if(v === "granted" && !loaded){
        gtag("consent", "update", {ad_storage:"granted", ad_user_data:"granted", ad_personalization:"granted"});
        gtag("js", new Date());
        gtag("config", window.EBZ_ADS_ID);
        if(window.EBZ_CONVERSION){ gtag("event", "conversion", {send_to: window.EBZ_CONVERSION}); } // nur auf /danke/
        loadAds();
      }
    }
    function open(){ if(box){ box.hidden = false; } }
    var v = get();
    if(v){ apply(v); } else { open(); }
    document.querySelectorAll(".js-cookie").forEach(function(b){
      b.addEventListener("click", function(){
        var c = b.getAttribute("data-choice"), was = get(); put(c); box.hidden = true;
        if(c === "granted"){ apply(c); }
        else if(was === "granted"){ location.reload(); } // Widerruf: Seite ohne Google-Skript neu laden
      });
    });
    document.querySelectorAll(".js-cookie-settings").forEach(function(l){
      l.addEventListener("click", function(e){ e.preventDefault(); open(); });
    });
  })();

  // Kontaktformular: JSON-POST an den Webhook, Fallback mailto
  document.querySelectorAll("form.js-contact").forEach(function(form){
    var msg = form.querySelector(".form-msg");
    function show(kind, html){ msg.hidden = false; msg.className = "form-msg form-msg--" + kind; msg.innerHTML = html; }
    form._ebzStart = Date.now();
    form.addEventListener("submit", function(ev){
      ev.preventDefault();
      var req = ["name","email","tel","plz"], ok = true, plzBad = false, telBad = false, baseBad = false;
      req.forEach(function(n){ var el = form.querySelector('[name="'+n+'"]'); if(!el) return;
        var v = el.value.trim();
        var bad = !v || (n==="email" && v.indexOf("@")<0) || (n==="plz" && !/^[1-9][0-9]{3}$/.test(v))
          || (n==="tel" && (v.replace(/\D/g, "").length < 6 || /[^0-9+()\/.\s-]/.test(v)));
        if(n==="plz" && bad) plzBad = true;
        if(n==="tel" && bad) telBad = true;
        if((n==="name" || n==="email") && bad) baseBad = true;
        el.classList.toggle("is-invalid", bad); if(bad) ok = false; });
      form.querySelectorAll(".is-invalid").forEach(function(el){ el.addEventListener("input", function(){ el.classList.remove("is-invalid"); }, {once: true}); });
      var consent = form.querySelector('[name="datenschutz"]');
      if(consent && !consent.checked){ ok = false; show("err", "Bitte bestätigen Sie die Datenschutzerklärung."); }
      if(!ok){ if(!consent || consent.checked) show("err", baseBad ? "Bitte Name und eine gültige E-Mail-Adresse angeben." : telBad ? "Bitte eine Telefonnummer angeben, unter der wir Sie erreichen (z. B. 0650 123 45 67)." : plzBad ? "Bitte eine österreichische Postleitzahl angeben (4 Ziffern, z. B. 9500)." : "Bitte Name und eine gültige E-Mail-Adresse angeben."); return; }
      var data = {};
      new FormData(form).forEach(function(v, k){ if(k !== "ebz_hp") data[k] = v; });
      // Lockfeld: nie still verwerfen (Autofill kann es fuellen), sondern als "website" an Make; Make sortiert es als Spam-Verdacht aus
      var hp = form.querySelector('[name="ebz_hp"]'); data.website = hp ? hp.value : "";
      data.seite = location.href; data.zeit = new Date().toISOString();
      // Spamschutz: Make prueft beides (Pruefwert nur ueber dieses Skript, Ausfuellzeit in Sekunden)
      data.k = "ebz-form-2026"; data.t = Math.round((Date.now() - (form._ebzStart || Date.now())) / 1000);
      msg.hidden = true; form.classList.add("is-sending");
      fetch(form.action, {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify(data)})
        .then(function(r){ if(!r.ok) throw new Error(r.status); return r.text(); })
        .then(function(){ form.classList.remove("is-sending"); form.reset();
          show("ok", "Danke! Ihre Anfrage ist bei uns in Villach angekommen. Wir melden uns innerhalb eines Werktags.");
          var thanks = form.querySelector(".js-thanks");
          if(thanks){ setTimeout(function(){ location.href = thanks.href; }, 400); } })
        .catch(function(){ form.classList.remove("is-sending");
          var mail = form.getAttribute("data-mailto");
          var body = encodeURIComponent("Name: "+(data.name||"")+"\nE-Mail: "+(data.email||"")+"\nTelefon: "+(data.tel||"")+"\nPLZ/Ort: "+(data.plz||"")+"\n\n"+(data.msg||""));
          show("err", "Das Formular konnte gerade nicht gesendet werden. Bitte rufen Sie uns an oder <a href=\"mailto:"+mail+"?subject=Beratungsanfrage&body="+body+"\">senden Sie Ihre Anfrage per E-Mail</a>."); });
    });
  });

  var sticky = document.querySelector(".sticky-cta");
  var hero = document.querySelector(".hero");
  if(sticky && hero && "IntersectionObserver" in window){
    var so = new IntersectionObserver(function(entries){
      sticky.style.transform = entries[0].isIntersecting ? "translateY(120%)" : "translateY(0)";
    }, {threshold:0});
    so.observe(hero);
  }
})();
