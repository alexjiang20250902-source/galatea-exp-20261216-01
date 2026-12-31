// figure-block structure probe core (arXiv HTML, LaTeXML rendering)
// emits compact one-line summary for the interactive_probe error channel
function norm(s){ return (s||"").replace(/\s+/g," ").trim(); }

function figprobe(id){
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
    var flat = norm(cl.textContent);

    var fs = doc.querySelectorAll("figure"), n = fs.length;
    var nimg=0, capn=0, dup=0, zero=0, wfig=0, alt=0, iv=0, fmath=0, ftab=0, nosrc=0;
    for (var i=0;i<fs.length;i++){
      var f = fs[i];
      var im = f.querySelectorAll("img");
      if (im.length) nimg++;
      for (var j=0;j<im.length;j++) if (im[j].getAttribute("alt")) alt++;
      if (f.getAttribute("id")) iv++;
      if (f.querySelector("math")) fmath++;
      if (f.querySelector("table")) ftab++;
      if (!f.querySelector("img") && !f.querySelector("math") && !f.querySelector("table")) nosrc++;
      var c = f.querySelector("figcaption");
      if (c){
        var ct = norm(c.textContent);
        if (ct){
          capn++;
          var occ = flat.split(ct).length - 1;
          if (occ >= 2) dup++;
          if (occ === 0) zero++;
          if (/^Figure\s*\d/.test(ct)) wfig++;
        }
      }
    }
    return "FIG " + id + " n=" + n + " img=" + nimg + " alt=" + alt +
           " cap=" + capn + " dup=" + dup + " zero=" + zero +
           " id=" + iv + " wfig=" + wfig + " m=" + fmath + " t=" + ftab + " o=" + nosrc;
  } catch(e){ return "E" + (e.name || ""); }
}
