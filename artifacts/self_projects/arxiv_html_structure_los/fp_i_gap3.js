// Deeper: in 2404.14219 there are 7 figure.ltx_table but only 1 real <table>.
// What DOM implements the other 6 table bodies? Dump 3-level tag/class tree, plus aria role counts.
function fpI(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var fs = doc.querySelectorAll("figure");
    var sig = {}, out = "";
    var roleT = doc.querySelectorAll('[role="table"]').length;
    var roleR = doc.querySelectorAll('[role="row"]').length;
    var ltab = doc.querySelectorAll('.ltx_tabular').length;
    var tabu = doc.querySelectorAll('tabular').length;
    for (var i=0;i<fs.length;i++){
      var f = fs[i], c = f.querySelector("figcaption");
      var ct = c ? (c.textContent||"").replace(/\s+/g," ").trim() : "";
      if (!/^Table/.test(ct)) continue;
      // collect descendant tag.class multiset signature (top 3 distinct)
      var all = f.querySelectorAll("*"), s = "";
      var cnt = {};
      for (var j=0;j<all.length;j++){
        var e = all[j], k = e.tagName + (e.className && typeof e.className === "string" ? "." + e.className.split(" ")[0] : "");
        cnt[k] = (cnt[k]||0)+1;
      }
      var ks = Object.keys(cnt).sort(function(a,b){return cnt[b]-cnt[a];}).slice(0,4);
      for (var q=0;q<ks.length;q++) s += ks[q] + "x" + cnt[ks[q]] + " ";
      var key = s.slice(0,60);
      sig[key] = (sig[key]||0)+1;
    }
    var sk = Object.keys(sig);
    for (var m=0;m<sk.length;m++) out += "[" + sk[m] + "]=" + sig[sk[m]] + " ; ";
    return "roleT" + roleT + " roleR" + roleR + " ltxTab" + ltab + " tabu" + tabu + " :: " + out;
  } catch(e){ return "E" + (e.name || ""); }
}
