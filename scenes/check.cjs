/* node check.cjs <playwright-core dir> <screenshot dir> [index.html]: opens every scene from its button on the card in the built page: every step of every scene, both themes, four widths, still mode, typing box. */
/* the words that carry the lesson, per command and step: they and the start of their row must be inside the output box at 390 px */
const TELL = { mtr: [["8.8.8.8"], ["0.0%"], ["60.0%", "0.0%"], 0, ["Loss%"]], tracepath: [["10.8.0.1"], ["no reply"], ["reached"]], ping: [["time=0.42 ms"], ["3% packet loss"]], ss: [["*:443", "apache2", "pid=1201"], ["*:443", "127.0.0.1:3306", "0.0.0.0:8081"]], nc: [["succeeded!"], ["Connection refused"], ["timed out"]], tcpdump: [["Flags [S]"], ["Flags [S.]", "ens18"], ["Flags [S]"]], dig: [["status: NOERROR"], ["300"], 0], resolvectl: [["link: ens18"], 0], ufw: [["DENY IN", "198.51.100.23"], ["ALLOW IN", "Anywhere"], 0], nft: [0, ["tcp dport 443 drop"]], openssl: [0, ["CN = app.example.com"], ["0 (ok)"]], curl: [["Connected to"], ["verify ok"], ["200"], ["tls=0.068", "ttfb=0.912"]], ssh: [0, 0], kubectl: [["successfully rolled out"], ["timed out"], ["nginx 1.28", "bad tag test"]], kill: [0, 0, 0], systemctl: [0, 0] };
const [, , pw, shots, file = "../index.html"] = process.argv, { chromium } = require(pw), path = require("path"), SHOWN = Object.values(require("./shown.json"));
/* runs in the page: open scene i from its card's button (and close the one before) */
const helper = titles => {
  window.pick = async i => {
    const old = document.querySelector(".cv-host"); if (old) old.previousElementSibling.click();
    const card = [...document.querySelectorAll("#m-command-decoder .cmd-card")].find(c => c.querySelector("h3").textContent.split(" \u2014 ")[0] === titles[i]);
    location.hash = "#" + card.id;
    for (let k = 0; k < 100 && !card.querySelector(".cv-go"); k++) { card.scrollIntoView(); await new Promise(r => setTimeout(r, 50)); }
    card.querySelector(".cv-go").click(); window.cv = document.querySelector(".cv-host").cv;
    card.querySelector(".cv-go").scrollIntoView();
  };
};
(async () => {
  const b = await chromium.launch({ executablePath: "/usr/bin/google-chrome", headless: true }), bad = [], url = "file://" + path.resolve(__dirname, file);
  let steps = 0, low = 99, reqs = 0;
  for (const [w, h] of [[1280, 900], [1100, 900], [960, 900], [390, 844]]) for (const theme of ["light", "dark"]) for (const reducedMotion of ["no-preference", "reduce"]) {
    const c = await b.newContext({ viewport: { width: w, height: h }, reducedMotion, colorScheme: theme }), p = await c.newPage(), tag = `${w}-${theme}-${reducedMotion}`;
    p.on("console", m => bad.push(tag + " console: " + m.text())); p.on("pageerror", e => bad.push(tag + " error: " + e)); p.on("request", r => { if (r.url().split("#")[0] !== url && !/^(data|blob):/.test(r.url())) { reqs++; bad.push("request " + r.url()); } });
    await p.goto(url); await p.evaluate(helper, SHOWN.map(x => x.card)); await p.evaluate(() => { window.CV_PLAYS = cvPlays(); });
    const N = await p.evaluate(() => CV_PLAYS.map(x => x.steps.length));
    for (let i = 0; i < N.length; i++) {
      await p.evaluate(i => pick(i), i);
      for (let k = 0; k < N[i]; k++) {
        steps++;
        await p.evaluate(k => cv.show(k), k);
        if (reducedMotion !== "reduce") await p.waitForTimeout(40);
        const r = await p.evaluate(() => {
          const out = [], lum = c => { const v = c.map(x => (x /= 255) <= .03928 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; };
          /* any colour as [r, g, b, alpha]; backgrounds are laid over each other from the outside in */
          const rgb = s => { const v = (s.replace(/^color\(srgb/, "").match(/[\d.]+(e-?\d+)?/g) || []).map(Number); return s.startsWith("color(srgb") ? [...v.slice(0, 3).map(x => x * 255), v[3] ?? 1] : [...v.slice(0, 3), v[3] ?? 1]; }; let low = 99;
          const under = e => { const up = []; for (let q = e; q; q = q.parentElement) up.unshift(rgb(getComputedStyle(q).backgroundColor)); return up.reduce((a, c) => a.map((x, i) => x * (1 - c[3]) + c[i] * c[3]), [255, 255, 255]); };
          const root = document.querySelector(".vz"), W = document.querySelector(".cv-st").getBoundingClientRect();
          if (document.documentElement.scrollWidth > innerWidth) out.push("page scrolls sideways " + document.documentElement.scrollWidth);
          for (const e of root.querySelectorAll("*")) {
            if (e.closest("svg") || !e.getClientRects().length || ![...e.childNodes].some(n => n.nodeType === 3 && n.data.trim())) continue;
            const s = getComputedStyle(e); if (parseFloat(s.fontSize) < 12) out.push("small text " + s.fontSize + " " + e.textContent.slice(0, 20));
            const bg = under(e);
            const a = lum(rgb(s.color).slice(0, 3)), d = lum(bg), k = (Math.max(a, d) + .05) / (Math.min(a, d) + .05); low = Math.min(low, k);
            if (k < 4.5) out.push("contrast " + k.toFixed(2) + " " + e.className + " " + e.textContent.slice(0, 20));
          }
          const R = [...document.querySelectorAll(".cv-tag")].map(e => e.getBoundingClientRect());
          R.forEach((a, i) => { if (a.left < W.left - 1 || a.right > W.right + 1 || a.bottom > W.bottom + 1) out.push("tag " + (i + 1) + " outside"); R.slice(i + 1).forEach((q, j) => { if (a.left < q.right && q.left < a.right && a.top < q.bottom && q.top < a.bottom) out.push("tags overlap " + (i + 1) + "," + (i + j + 2)); }); });
          for (const e of document.querySelectorAll(".cv-lb")) { const a = e.getBoundingClientRect(); [...document.querySelectorAll(".cv-tag,.cv-lb")].forEach(o => { if (o === e) return; const q = o.getBoundingClientRect(); if (a.left < q.right - 1 && q.left < a.right - 1 && a.top < q.bottom - 1 && q.top < a.bottom - 1) out.push("label " + e.textContent + " covers " + o.textContent); }); if (a.left < W.left || a.right > W.right || a.top < W.top) out.push("label outside " + e.textContent); }
          if (/undefined|\{\w\}/.test(root.textContent)) out.push("raw placeholder");
          return { out, low };
        });
        if (w === 390) (await p.evaluate(([i, k, T]) => {
          const pre = document.querySelector(".vz pre"), B = pre.getBoundingClientRect(), out = [], want = T[CV_PLAYS[i].id][k], inside = q => q.left >= B.left && q.right <= B.right && q.width > 0;
          if (!want !== pre.hidden) return ["no telling words listed for this output"];
          for (const t of want || []) {
            const L = [...pre.children].filter(e => e.textContent.includes(t)); if (!L.length) { out.push("telling words missing: " + t); continue; }
            for (const e of L) { const n = e.firstChild, at = e.textContent.indexOf(t), r = document.createRange(), s = e.textContent.search(/[^ >!]/); /* word by word: a space at a line end may hang outside */ let from = at; const ok = t.split(" ").every(x => { const o = e.textContent.indexOf(x, from); from = o + x.length; r.setStart(n, o); r.setEnd(n, from); const R = [...r.getClientRects()].filter(q => q.width); return R.length && R.every(inside); }); if (!ok) out.push("hidden on phone: " + t); r.setStart(n, s); r.setEnd(n, s + 1); if (!inside(r.getBoundingClientRect())) out.push("row start hidden: " + t); }
          }
          return out;
        }, [i, k, TELL])).forEach(x => bad.push(`${tag} play ${i} step ${k + 1}: ${x}`));
        low = Math.min(low, r.low); r.out.forEach(x => bad.push(`${tag} play ${i} step ${k + 1}: ${x}`));
        if (reducedMotion === "reduce") await p.locator(".vz").screenshot({ path: `${shots}/${w}-${theme}-${String(i).padStart(2, "0")}-${k + 1}.png` });
      }
    }
    if (w === 1280 && reducedMotion === "reduce" && theme === "light") {
      for (let i = 0; i < N.length; i++) {
        await p.evaluate(i => pick(i), i);
        const u = await p.evaluate(i => { const y = CV_PLAYS[i], f = (t, d) => t.replace(/\{(\w)\}/g, (_, k) => ({ ...y.def, ...d })[k]); return [f(y.line), ...y.steps.filter(s => s.l).map(s => f(s.l, s.def))].flatMap(l => { const r = cv.read(l); return r.ok ? r.unknown.map(x => l + " -> " + x) : [l + " -> not parsed"]; }); }, i);
        u.forEach(x => bad.push("own line has an unknown piece: " + x));
      }
      /* a line plays only a step that is true for all of it (tests/test_scenes.py has the long list, without a browser): [scene, line, step or 0, what must be on screen] */
      for (const [id, t, step, want] of [["kubectl", "kubectl delete deploy/api", 0, "not your command"], ["kill", "kill -0 4242", 0, "not your command"], ["nft", "sudo nft flush ruleset", 0, "not your command"], ["ss", "sudo ss -ltnp 'sport = :22'", 0, "on this card 'sport = :443'"], ["curl", "curl -v https://db.test:8443/", 0, "not your command"], ["kill", "kill -9 4242", 2, "4242"], ["ssh", "ssh -N -L 9000:db.internal:3306 me@db.test", 1, "port 9000 opens"], ["systemctl", "sudo systemctl stop redis", 1, "of redis"], ["dig", "dig db.test", 1, "db.test"], ["mtr", "ping 1.1.1.1", 0, "It explains mtr"]]) {
        await p.evaluate(id => pick(CV_PLAYS.findIndex(x => x.id === id)), id); await p.fill(".vz input", t); await p.press(".vz input", "Enter");
        const r = await p.evaluate(() => { const c = document.querySelector(".vz"); return { all: c.innerText, not: !c.querySelector(".cv-own").hidden, moves: c.querySelectorAll(".cv-mv li").length, pre: !c.querySelector("pre").hidden, at: +c.querySelector(".cv-side small").textContent.split(" ")[1] }; });
        if (!r.all.includes(want) || (step ? r.not || r.at !== step || !r.moves : !r.not || r.moves || r.pre)) bad.push("typed line: " + t + " " + JSON.stringify({ ...r, all: "" }));
      }
    }
    if (reducedMotion !== "reduce" && theme === "light") {
      await p.evaluate(() => pick(0));
      const type = async t => { await p.fill(".vz input", t); await p.press(".vz input", "Enter"); return p.evaluate(() => ({ say: document.querySelector(".vz [role=status]").innerText, tag: document.querySelectorAll(".cv-tag")[4].textContent, cmd: document.querySelector(".cv-cmd").innerText.replace(/\n/g, " "), step: document.querySelector(".cv-side small").textContent, inj: document.querySelectorAll(".vz img,.vz script").length })); };
      for (const t of ["mtr 8.8.8.8", "mtr -rwbc 100 8.8.8.8", "mtr -Q 1.1.1.1", "<img src=x onerror=alert(1)>", "mtr <img src=x onerror=alert(1)>", "mtr '<b>x</b>'", "mtr `id` $(id)", "ping 1.1.1.1", ""]) console.log(w, JSON.stringify(t), JSON.stringify(await type(t)));
      /* keys, focus, replay to the end */
      await p.evaluate(() => cv.show(1)); await p.focus(".cv-st"); await p.keyboard.press("ArrowRight"); await p.keyboard.press(" ");
      console.log(w, "keys", await p.evaluate(() => [document.querySelector(".cv-side small").textContent, document.querySelector(".cv-nav button:nth-child(2)").textContent, getComputedStyle(document.activeElement).outlineStyle]));
      await p.keyboard.press("ArrowLeft"); await p.waitForTimeout(400); await p.screenshot({ path: `${shots}/moving-${w}.png` }); await p.waitForTimeout(5500);
      console.log(w, "after 6 s", await p.evaluate(() => [document.querySelectorAll(".cv-lb").length, document.querySelector(".cv-nav button:nth-child(2)").getAttribute("aria-disabled"), document.activeElement.className]));
    }
    await c.close();
  }
  console.log("steps checked", steps, "lowest contrast", low.toFixed(2), "requests", reqs, "faults", bad.length); console.log([...new Set(bad)].slice(0, 60).join("\n"));
  await b.close();
})();
