/* The Royal Plate: interactions. Each block runs only if its elements are on the page. */
(function () {
  "use strict";
  var config = window.SITE_CONFIG || {};
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  document.documentElement.classList.add("js");

  /* Images that fail to load reveal the branded placeholder behind them */
  $$("main img[loading], main img[fetchpriority]").forEach(function (img) {
    function fail() { img.classList.add("img-missing"); }
    if (img.complete && img.naturalWidth === 0 && img.loading !== "lazy") fail();
    img.addEventListener("error", fail);
    img.addEventListener("load", function () { img.classList.remove("img-missing"); });
  });

  /* Mobile navigation */
  var toggle = $(".nav-toggle"), nav = $("#nav");
  if (toggle && nav) {
    var wide = window.matchMedia("(min-width: 1000px)");
    var background = $$("main, .site-footer, .dock");
    var setMenu = function (open) {
      toggle.setAttribute("aria-expanded", String(open));
      nav.classList.toggle("open", open);
      document.body.classList.toggle("menu-open", open);
      background.forEach(function (el) { el.inert = open; });
    };
    toggle.hidden = false;
    toggle.addEventListener("click", function () { setMenu(toggle.getAttribute("aria-expanded") !== "true"); });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) { setMenu(false); toggle.focus(); }
    });
    wide.addEventListener("change", function () { setMenu(false); });
    window.addEventListener("pageshow", function () { setMenu(false); });
  }

  /* WhatsApp buttons and demo notice */
  var notice = $("#notice");
  var number = String(config.whatsappNumber || "").replace(/\D/g, "");
  $$("[data-whatsapp]").forEach(function (a) {
    if (number) {
      a.href = "https://wa.me/" + number + "?text=" + encodeURIComponent(config.whatsappMessage || "");
      a.target = "_blank"; a.rel = "noopener";
      return;
    }
    a.setAttribute("role", "button");
    a.addEventListener("click", function (e) {
      e.preventDefault();
      $("#notice-text").textContent = "This is a demo website, so no WhatsApp number is connected. On a live site, this button opens a chat with the restaurant.";
      notice.showModal();
    });
    a.addEventListener("keydown", function (e) { if (e.key === " ") { e.preventDefault(); a.click(); } });
  });

  /* Map embed, if configured */
  var map = $("#map");
  if (map && /^https:\/\/www\.google\.com\/maps\/embed/.test(config.mapEmbedUrl || "")) {
    var frame = document.createElement("iframe");
    frame.src = config.mapEmbedUrl; frame.title = "Restaurant location on Google Maps"; frame.loading = "lazy";
    map.replaceChildren(frame);
  }

  /* Category filters for the menu and gallery */
  $$("[data-filters]").forEach(function (bar) {
    var list = $(bar.getAttribute("data-filters"));
    var buttons = $$("[data-filter]", bar), veg = $("#veg-only", bar), active = "all";
    var isMenu = list.id === "menu-list";
    function apply() {
      var shown = 0;
      $$("[data-cat]", list).forEach(function (el) {
        var match = active === "all" || el.getAttribute("data-cat") === active;
        if (isMenu) {
          var count = 0;
          $$(".dish", el).forEach(function (d) {
            var ok = !(veg && veg.checked) || !!$(".diet-veg", d);
            d.hidden = !ok; if (ok) count++;
          });
          match = match && count > 0;
          if (match) shown += count;
        } else if (match) shown++;
        el.hidden = !match;
      });
      buttons.forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-filter") === active)); });
      if (isMenu) {
        $("#menu-empty").hidden = shown > 0;
        $("#menu-status").textContent = shown + " dishes shown";
      }
    }
    function select(name, scroll) {
      active = name; apply();
      var btn = buttons.filter(function (b) { return b.getAttribute("data-filter") === name; })[0];
      var row = btn.parentElement;
      row.scrollLeft = btn.offsetLeft - row.offsetLeft - (row.clientWidth - btn.offsetWidth) / 2;
      /* if the visitor is far down the list, bring the start of the results into view */
      if (scroll && list.getBoundingClientRect().top < 0) list.scrollIntoView({ block: "start" });
    }
    buttons.forEach(function (b) {
      b.addEventListener("click", function () {
        var name = b.getAttribute("data-filter");
        select(name, true);
        if (isMenu) history.replaceState(null, "", name === "all" ? location.pathname : "#" + name);
      });
    });
    if (veg) veg.addEventListener("change", apply);
    window.addEventListener("hashchange", function () {
      var name = location.hash.slice(1);
      if (buttons.some(function (b) { return b.getAttribute("data-filter") === name; })) select(name, true);
    });
    bar.hidden = false;
    var fromHash = location.hash.slice(1);
    if (buttons.some(function (b) { return b.getAttribute("data-filter") === fromHash; })) select(fromHash, false);
    else apply();
  });

  /* Gallery lightbox */
  var box = $("#lightbox");
  if (box && box.showModal) {
    var set = [], index = 0, startX = null;
    var show = function (i) {
      index = (i + set.length) % set.length;
      var tile = set[index], img = $("#lb-img");
      img.src = tile.href; img.alt = $("img", tile).alt;
      $("#lb-cap").textContent = tile.getAttribute("data-caption") + " (" + (index + 1) + " of " + set.length + ")";
    };
    $$(".tile").forEach(function (tile) {
      tile.addEventListener("click", function (e) {
        if (e.ctrlKey || e.metaKey || e.shiftKey) return;
        e.preventDefault();
        set = $$(".tile").filter(function (t) { return !t.closest("li").hidden; });
        show(set.indexOf(tile));
        box.showModal();
      });
    });
    box.addEventListener("click", function (e) {
      var action = e.target.getAttribute("data-lb");
      if (action === "close" || e.target === box) box.close();
      else if (action) show(index + (action === "next" ? 1 : -1));
    });
    box.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") show(index + 1);
      if (e.key === "ArrowLeft") show(index - 1);
    });
    box.addEventListener("touchstart", function (e) { startX = e.touches[0].clientX; }, { passive: true });
    box.addEventListener("touchend", function (e) {
      if (startX === null) return;
      var dx = e.changedTouches[0].clientX - startX; startX = null;
      if (Math.abs(dx) > 50) show(index + (dx < 0 ? 1 : -1));
    });
  }

  /* Reservation form (demo: validates and summarises, never sends) */
  var form = $("#reservation-form");
  if (form) {
    var f = {};
    ["name", "phone", "guests", "date", "time", "requests"].forEach(function (id) { f[id] = $("#" + id); });
    var MAX_DAYS = 60, NOTICE_MIN = 60, tried = false;
    var pad = function (n) { return (n < 10 ? "0" : "") + n; };
    /* current date and minutes in Kolkata (UTC+05:30), whatever the visitor's time zone */
    var istNow = function () {
      var d = new Date(Date.now() + 330 * 60000);
      return { date: d.toISOString().slice(0, 10), minutes: d.getUTCHours() * 60 + d.getUTCMinutes() };
    };
    var addDays = function (iso, n) { var d = new Date(iso + "T00:00:00Z"); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); };
    var label = function (m) { var h = Math.floor(m / 60); return ((h + 11) % 12 + 1) + ":" + pad(m % 60) + (h < 12 ? " am" : " pm"); };
    var setLimits = function () { var today = istNow().date; f.date.min = today; f.date.max = addDays(today, MAX_DAYS); };

    /* Half-hour slots; last seating one hour before closing (Fri to Sun close later) */
    var slots = function (iso) {
      var day = new Date(iso + "T00:00:00Z").getUTCDay();
      var close = (day === 0 || day === 5 || day === 6) ? 23 * 60 + 30 : 22 * 60 + 30;
      var now = istNow(), out = [];
      for (var m = 12 * 60; m <= close - 60; m += 30) {
        if (iso !== now.date || m >= now.minutes + NOTICE_MIN) out.push(m);
      }
      return out;
    };
    var dateError = function () {
      var v = f.date.value, today = istNow().date;
      if (!v) return "Choose a date.";
      if (v < today) return "Choose today or a later date.";
      if (v > addDays(today, MAX_DAYS)) return "Choose a date within the next " + MAX_DAYS + " days.";
      return "";
    };
    var fillTimes = function () {
      var keep = f.time.value, list = dateError() ? [] : slots(f.date.value);
      var first = list.length ? "Select a time" : (dateError() ? "Choose a date first" : "No times left today");
      f.time.replaceChildren(new Option(first, ""));
      list.forEach(function (m) { f.time.add(new Option(label(m), pad(Math.floor(m / 60)) + ":" + pad(m % 60))); });
      f.time.disabled = !list.length;
      f.time.value = keep; if (f.time.selectedIndex < 0) f.time.value = "";
    };

    var rules = {
      name: function (v) {
        if (!v) return "Enter your name.";
        if (v.length < 2 || !/^[\p{L}\p{M}][\p{L}\p{M} .'’-]*$/u.test(v)) return "Enter a name using letters, at least 2 characters.";
        return "";
      },
      phone: function (v) {
        if (!v) return "Enter your mobile number.";
        var d = v.replace(/[\s()-]/g, "").replace(/^(\+91|91(?=\d{10}$)|0(?=\d{10}$))/, "");
        return /^[6-9]\d{9}$/.test(d) ? "" : "Enter a 10-digit Indian mobile number starting with 6, 7, 8 or 9.";
      },
      guests: function (v) { return v ? "" : "Select the number of guests."; },
      date: dateError,
      time: function (v) {
        if (dateError()) return "Choose a valid date, then a time.";
        if (!slots(f.date.value).length) return "No times are left today. Choose another date.";
        if (!v) return "Select a time.";
        var p = v.split(":");
        return slots(f.date.value).indexOf(+p[0] * 60 + +p[1]) < 0 ? "That time has passed. Select another." : "";
      },
      requests: function (v) { return v.length > 300 ? "Keep requests within 300 characters." : ""; }
    };
    var check = function (id) {
      var el = f[id], msg = rules[id](el.value.trim());
      $("#" + id + "-error").textContent = msg;
      el.setAttribute("aria-invalid", String(!!msg));
      var describe = [];
      if ($("#" + id + "-hint")) describe.push(id + "-hint");
      if (msg) describe.push(id + "-error");
      if (describe.length) el.setAttribute("aria-describedby", describe.join(" ")); else el.removeAttribute("aria-describedby");
      return !msg;
    };
    var summaryBox = $("#form-summary");
    Object.keys(f).forEach(function (id) {
      var el = f[id];
      el.addEventListener("blur", function () { if (el.value || tried) check(id); });
      el.addEventListener(el.tagName === "SELECT" || id === "date" ? "change" : "input", function () {
        if (id === "date") { fillTimes(); check("date"); if (tried) check("time"); }
        else if (tried || el.getAttribute("aria-invalid") === "true") check(id);
        if (tried && !$$("[aria-invalid='true']", form).length) summaryBox.hidden = true;
      });
    });
    f.requests.addEventListener("input", function () { $("#count").textContent = f.requests.value.length; });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      tried = true;
      setLimits();
      var bad = Object.keys(f).filter(function (id) { return !check(id); });
      if (bad.length) {
        summaryBox.textContent = bad.length === 1 ? "Please correct 1 field below." : "Please correct " + bad.length + " fields below.";
        summaryBox.hidden = false;
        (f[bad[0]].disabled ? f.date : f[bad[0]]).focus();
        return;
      }
      summaryBox.hidden = true;
      var date = new Date(f.date.value + "T00:00:00Z").toLocaleDateString("en-IN", { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
      var rows = [["Name", f.name.value.trim()], ["Mobile", f.phone.value.trim()], ["Date", date],
        ["Time", f.time.options[f.time.selectedIndex].text + " IST"], ["Guests", f.guests.value],
        ["Requests", f.requests.value.trim() || "None"]];
      $("#summary").replaceChildren.apply($("#summary"), rows.map(function (r) {
        var div = document.createElement("div"), dt = document.createElement("dt"), dd = document.createElement("dd");
        dt.textContent = r[0]; dd.textContent = r[1]; div.append(dt, dd); return div;
      }));
      form.hidden = true;
      var done = $("#confirmation"); done.hidden = false; done.focus();
      done.scrollIntoView({ block: "start" });
    });
    $("#again").addEventListener("click", function () {
      form.reset(); tried = false; fillTimes(); $("#count").textContent = "0";
      Object.keys(f).forEach(function (id) { f[id].removeAttribute("aria-invalid"); $("#" + id + "-error").textContent = ""; });
      $("#confirmation").hidden = true; form.hidden = false; f.name.focus();
    });
    setLimits(); fillTimes();
    $("button[type='submit']", form).disabled = false;
  }
})();
