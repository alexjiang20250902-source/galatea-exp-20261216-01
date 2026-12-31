// Follow-up: the caption-prefix rule has a residual class — captions that start with "Figure"/"Table"
// but were NOT counted by the strict /^Figure\s*\d/ test. This probe resolves what those blocks are.
function fpG(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    if (raw.length < 2000) return "tiny";
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var fs = doc.querySelectorAll("figure"), n = fs.length;
    var Tall=0, Ttab=0, Timg=0, Fall=0, Fd=0, Fnd=0, FndT=0, FndI=0, Oth=0, samp="";
    for (var i=0;i<n;i++){
      var f = fs[i], hasT = !!f.querySelector("table"), hasI = !!f.querySelector("img");
      var c = f.querySelector("figcaption");
      var ct = c ? (c.textContent||"").replace(/\s+/g," ").trim() : "";
      if (/^Table/.test(ct)) { Tall++; if (hasT) Ttab++; if (hasI) Timg++; }
      else if (/^Figure/.test(ct)) {
        Fall++;
        if (/^Figure\s*\d/.test(ct)) Fd++;
        else { Fnd++; if (hasT) FndT++; if (hasI) FndI++; if (!samp) samp = ct.slice(0, 22); }
      } else { Oth++; if (!samp) samp = "OT:" + ct.slice(0, 20); }
    }
    return "n" + n + " T" + Tall + "/" + Ttab + "/" + Timg + " F" + Fall + "/" + Fd + " Nd" + Fnd + "/" + FndT + "/" + FndI + " O" + Oth + " [" + samp + "]";
  } catch(e){ return "E" + (e.name || ""); }
}
