// Figure-block structure probe, multi-paper compact form (arXiv HTML, LaTeXML).
// One compact line per paper, designed to fit eye.interactive_probe error channel (~110 chars for 2 papers).
// fields: n=figure count | i=figures with <img> | a=imgs with alt | c=non-empty figcaption
//         d=caption appears >=2x in flat text | z=caption appears 0x | w=caption starts with "Figure N"
//         o=figures with no img/math/table | m=figures with <math> | t=figures with <table>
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
    var nimg=0, capn=0, dup=0, zero=0, wfig=0, alt=0, fmath=0, ftab=0, nosrc=0;
    for (var i=0;i<fs.length;i++){
      var f = fs[i];
      var im = f.querySelectorAll("img");
      if (im.length) nimg++;
      for (var j=0;j<im.length;j++) if (im[j].getAttribute("alt")) alt++;
      if (f.querySelector("math")) fmath++;
      if (f.querySelector("table")) ftab++;
      if (!im.length && !f.querySelector("math") && !f.querySelector("table")) nosrc++;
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
    return "n"+n+" i"+nimg+" a"+alt+" c"+capn+" d"+dup+" z"+zero+
           " w"+wfig+" o"+nosrc+" m"+fmath+" t"+ftab;
  } catch(e){ return "E"+(e.name||""); }
}

function fpRange(ids, lo, hi){
  var out = [];
  for (var i=lo; i<hi && i<ids.length; i++) out.push(i+" "+fpOne(ids[i]));
  return "M " + out.join(" | ");
}
