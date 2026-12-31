// figure-block probe v2: what is inside figures that carry no <img>?
// and: where does the "Figure N" label live relative to <figcaption>?
function norm(s){ return (s||"").replace(/\s+/g," ").trim(); }

function figprobe2(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    if (raw.length < 2000) return "tiny";
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var fs = doc.querySelectorAll("figure"), n = fs.length;
    var svg=0, obj=0, none=0, tagOut=0, preN=0, samp="";
    for (var i=0;i<fs.length;i++){
      var f = fs[i];
      var hasImg = !!f.querySelector("img");
      var hasSvg = !!f.querySelector("svg");
      var hasObj = !!f.querySelector("object,iframe,embed,canvas");
      var hasMath = !!f.querySelector("math");
      var hasTab = !!f.querySelector("table");
      if (hasSvg) svg++;
      if (hasObj) obj++;
      if (!hasImg && !hasSvg && !hasObj && !hasMath && !hasTab) none++;
      var c = f.querySelector("figcaption");
      var ct = c ? norm(c.textContent) : "";
      if (/^Figure\s*\d/.test(ct)) preN++;
      else if (ct && samp.length < 26) samp = samp ? samp + " // " + ct.slice(0,26) : ct.slice(0,26);
      // is there an ltx_tag that is NOT inside figcaption?
      var tg = f.querySelectorAll(".ltx_tag");
      var out = false;
      for (var j=0;j<tg.length;j++){
        var inside = c && (c.contains(tg[j]) || tg[j].contains(c));
        if (!inside) out = true;
      }
      if (out) tagOut++;
    }
    return "C " + id + " n=" + n + " svg=" + svg + " obj=" + obj + " none=" + none +
           " preN=" + preN + " tagOut=" + tagOut + " s:" + samp;
  } catch(e){ return "E" + (e.name || ""); }
}
