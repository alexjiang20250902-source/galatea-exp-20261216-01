// v2 (2026-12-31 15:5x): adds ni (img ELEMENT count), s (figures containing <svg>), b (figures containing <object>).
// drops a (alt), o (none), m (math) to keep the ~110-char error channel viable for 2 papers/call.
// v1 fields = n i a c d z w o m t ; v1 readout already recorded in
// notes/arxiv_html_figure_block_10paper_distribution_2026-12-31.md (10 papers, n=182, i=32, c=172, d=0, z=0).
// fields: n=figure count | i=figures with <img> | ni=total <img> ELEMENTS | s=figures with <svg> | b=figures with <object>
//         c=non-empty figcaption | d=caption appears >=2x in flat text | z=caption appears 0x | w=caption starts "Figure N" | t=figures with <table>
function fpNorm(s){ return (s||"").replace(/\s+/g," ").trim(); }

function fpOne(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    if (raw.length < 2000) return "tiny";
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var cl = doc.body.cloneNode(true);
    var k = cl.querySelectorAll("script,style,nav,header,footer");
    for (var i=0;i<k.length;i++) k[i].parentNode.removeChild(k[i]);
    var flat = fpNorm(cl.textContent);

    var fs = doc.querySelectorAll("figure"), n = fs.length;
    var nimg=0, nim=0, fsvg=0, fobj=0, capn=0, dup=0, zero=0, wfig=0, ftab=0;
    for (var i=0;i<fs.length;i++){
      var f = fs[i];
      var im = f.querySelectorAll("img");
      if (im.length) nimg++;
      nim += im.length;
      if (f.querySelector("svg")) fsvg++;
      if (f.querySelector("object")) fobj++;
      if (f.querySelector("table")) ftab++;
      var c = f.querySelector("figcaption");
      if (c){
        var ct = fpNorm(c.textContent);
        if (ct){
          capn++;
          var occ = flat.split(ct).length - 1;
          if (occ >= 2) dup++;
          if (occ === 0) zero++;
          if (/^Figure\s*\d/.test(ct)) wfig++;
        }
      }
    }
    return "n"+n+" i"+nimg+" ni"+nim+" s"+fsvg+" b"+fobj+
           " c"+capn+" d"+dup+" z"+zero+" w"+wfig+" t"+ftab;
  } catch(e){ return "E"+(e.name||""); }
}

function fpRange(ids, lo, hi){
  var out = [];
  for (var i=lo; i<hi && i<ids.length; i++) out.push(i+" "+fpOne(ids[i]));
  return "M " + out.join(" | ");
}
