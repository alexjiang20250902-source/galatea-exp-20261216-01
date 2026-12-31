// fp_t0 said: 2404.14219 has 7 figures whose caption starts "Table" — 0 <table>, 0 <tr>, 0 <img>, 0 <math>,
// yet all 7 contain the string "ltx_tabular". So what are these? Count class-name tokens inside those 7.
function fpT2(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    if (raw.length < 2000) return "tiny";
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var fs = doc.querySelectorAll("figure");
    var nt = 0, cls = {}, tags = {}, rows2 = 0, tagdiv = 0;
    for (var i = 0; i < fs.length; i++) {
      var f = fs[i], c = f.querySelector("figcaption");
      var ct = c ? (c.textContent || "").replace(/\s+/g, " ").trim() : "";
      if (!/^Table/.test(ct)) continue;
      nt++;
      var els = f.querySelectorAll("*");
      for (var j = 0; j < els.length; j++) {
        var e = els[j], t = e.tagName.toLowerCase();
        tags[t] = (tags[t] || 0) + 1;
        var cn = (typeof e.className === "string" ? e.className : "").split(/\s+/);
        for (var k = 0; k < cn.length; k++) if (cn[k]) cls[cn[k]] = (cls[cn[k]] || 0) + 1;
      }
      if (f.querySelector(".ltx_tr, .ltx_td, .ltx_tabular")) rows2++;
    }
    var a = [];
    for (var k2 in cls) if (/ltx_(tr|td|tabular|row|cell)/.test(k2)) a.push(k2 + ":" + cls[k2]);
    return "nt" + nt + " tabwrap" + rows2 + " [" + a.join(",") + "] tags:" +
           Object.keys(tags).map(function(k){return k + tags[k];}).join(",").slice(0, 40);
  } catch (e) { return "E" + (e.name || ""); }
}
