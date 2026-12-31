// 2026-12-31 dual-source figure-block probe: arxiv.org/html/<id> (LaTeXML, new pipeline)
// vs ar5iv.labs.arxiv.org/html/<id> (ar5iv render). Same LaTeX, two independent HTML renders.
// Goal: does the <figure>-block count / img count depend on WHICH render you read?
// fields per source: n=figure blocks | ni=img elements | s=blocks containing svg | t=blocks containing table
//                    c=non-empty figcaption | w=caption starts "Figure N" | id=figure has id | by=raw html bytes
function fpD(id){
  function one(base){
    try{
      var x = new XMLHttpRequest();
      x.open("GET", base + id, false); x.send(null);
      if (x.status !== 200) return "st" + x.status;
      var raw = x.responseText || "";
      if (raw.length < 2000) return "tiny" + raw.length;
      var doc = new DOMParser().parseFromString(raw, "text/html");
      var fs = doc.querySelectorAll("figure"), n = fs.length;
      var ni = 0, s = 0, t = 0, c = 0, w = 0, idd = 0;
      for (var i = 0; i < n; i++){
        var f = fs[i];
        ni += f.querySelectorAll("img").length;
        if (f.querySelector("svg")) s++;
        if (f.querySelector("table")) t++;
        if (f.getAttribute("id")) idd++;
        var cc = f.querySelector("figcaption");
        if (cc){
          var ct = (cc.textContent || "").replace(/\s+/g, " ").trim();
          if (ct) { c++; if (/^Figure\s*\d/.test(ct)) w++; }
        }
      }
      return "n" + n + " ni" + ni + " s" + s + " t" + t + " c" + c + " w" + w + " id" + idd + " by" + raw.length;
    } catch(e){ return "E" + (e.name || ""); }
  }
  return "A[" + one("https://arxiv.org/html/") + "] B[" + one("https://ar5iv.labs.arxiv.org/html/") + "]";
}
