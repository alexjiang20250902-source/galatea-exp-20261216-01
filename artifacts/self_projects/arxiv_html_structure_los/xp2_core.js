// S2-b out-of-sample scanner: same corrected metrics as xp_core.js, plus m = <math> count
// so we can test whether d (math double-write %) rises with formula density.
// returns: st<code> | p<pairs> g<fused> s<cellSubstr%> d<mathDup%> e<extLink%> k<KB> m<mathN> f<flatLen>
function xp2(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    if (raw.length < 2000) return "tiny" + raw.length;
    var doc = new DOMParser().parseFromString(raw, "text/html");
    function norm(s){ return (s||"").replace(/\s+/g," ").trim(); }
    var cl = doc.body.cloneNode(true);
    var k = cl.querySelectorAll("script,style,nav,header,footer");
    for (var i=0;i<k.length;i++) k[i].parentNode.removeChild(k[i]);
    var flat = norm(cl.textContent);

    var rows = doc.querySelectorAll("tr"), pairs=0, tg=0, cells=0, subok=0;
    for (var i=0;i<rows.length;i++){
      var cs = rows[i].children, prev = "";
      for (var j=0;j<cs.length;j++){
        var t = norm(cs[j].textContent); if (!t) continue;
        cells++; if (flat.indexOf(t) >= 0) subok++;
        if (prev){ pairs++; if (flat.indexOf(prev.slice(-6)+t.slice(0,6)) >= 0) tg++; }
        prev = t;
      }
    }
    var ms = doc.querySelectorAll("math"), dup = 0;
    for (var i=0;i<ms.length;i++){
      var an = ms[i].querySelector("annotation"); if (!an) continue;
      var tex = norm(an.textContent); if (!tex) continue;
      if (norm(ms[i].textContent).length >= 1.6 * tex.length) dup++;
    }
    var as = doc.querySelectorAll("a[href]"), ext = 0, extIn = 0;
    for (var i=0;i<as.length;i++){
      var h = as[i].getAttribute("href") || "";
      if (/^https?:\/\//.test(h)) { ext++; if (flat.indexOf(h) >= 0) extIn++; }
    }
    var pc = function(a,b){ return b ? Math.round(100*a/b) : -1; };
    return "p" + pairs + " g" + tg + " s" + pc(subok,cells)
      + " d" + pc(dup,ms.length) + " e" + pc(extIn,ext)
      + " k" + Math.round(raw.length/1000) + " m" + ms.length + " f" + flat.length;
  } catch(e){ return "E" + (e.name || ""); }
}

function xp2Range(ids, lo, hi){
  var out = [];
  for (var i=lo; i<hi && i<ids.length; i++) out.push(i + "=" + xp2(ids[i]));
  return "X " + out.join(" | ");
}
