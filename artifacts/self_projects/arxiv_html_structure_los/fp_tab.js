// Follow-up to fp_gap.js: 2404.14219 has 7 figures whose caption starts with "Table"
// but ZERO of them contain a <table> element (fp_g1: n15 T7/0/0 F8/8 Nd0/0/0 O0).
// What is actually inside those 7 blocks? Count descendant tags + ltx_tabular class.
function fpT(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    if (raw.length < 2000) return "tiny";
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var fs = doc.querySelectorAll("figure");
    var nt = 0, tab = 0, tr = 0, im = 0, ma = 0, tx = 0, hist = {}, samp = "";
    for (var i = 0; i < fs.length; i++) {
      var f = fs[i], c = f.querySelector("figcaption");
      var ct = c ? (c.textContent || "").replace(/\s+/g, " ").trim() : "";
      if (!/^Table/.test(ct)) continue;
      nt++;
      if (/ltx_tabular/.test(f.innerHTML)) tab++;
      tr += f.querySelectorAll("tr").length;
      im += f.querySelectorAll("img").length;
      ma += f.querySelectorAll("math").length;
      tx += f.querySelectorAll(".ltx_TEXT, .ltx_text").length;
      var els = f.querySelectorAll("*");
      for (var j = 0; j < els.length; j++) {
        var t = els[j].tagName.toLowerCase();
        hist[t] = (hist[t] || 0) + 1;
      }
      if (!samp) {
        var d = f.querySelector("div");
        samp = d ? (d.className || "").split(" ").join(".") : "";
      }
    }
    var hs = [];
    for (var k in hist) hs.push(k + hist[k]);
    return "nt" + nt + " tab" + tab + " tr" + tr + " im" + im + " ma" + ma +
           " tx" + tx + " [" + hs.slice(0, 7).join(",") + "] {" + samp.slice(0, 30) + "}";
  } catch (e) { return "E" + (e.name || ""); }
}
