// fp_o: fill the missing column. fp_k_table_shape.js already computed fTab (figure containing .ltx_tabular)
// and nTab (doc-wide .ltx_tabular count) but only 5/10 papers had it written into the table.
// This probe re-measures ALL 10 in one pass, and adds the union/intersection of the two table detectors:
//   fTab = figures containing .ltx_tabular ; fTbl = figures containing <table> ; fTd = caption /^Table\s*\d/
//   u    = figures where (.ltx_tabular OR /^Table/)   both = figures where (.ltx_tabular AND /^Table/)
//   nTab = doc-wide .ltx_tabular count
// return: fTab-nTab-fTbl-fTd-u-both   (short, to survive the ~108 char probe error channel)
function fpO(id){
  try{
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    if (raw.length < 2000) return "tiny" + raw.length;
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var fs = doc.querySelectorAll("figure");
    var fTab=0, fTbl=0, fTd=0, u=0, both=0;
    for (var i=0;i<fs.length;i++){
      var f = fs[i];
      var a = !!f.querySelector(".ltx_tabular");
      var b = !!f.querySelector("table");
      var c = f.querySelector("figcaption");
      var ct = c ? (c.textContent||"").replace(/\s+/g," ").trim() : "";
      var d = /^Table\s*\d/.test(ct);
      if (a) fTab++;
      if (b) fTbl++;
      if (d) fTd++;
      if (a || d) u++;
      if (a && d) both++;
    }
    var nTab = doc.querySelectorAll(".ltx_tabular").length;
    return fTab + "-" + nTab + "-" + fTbl + "-" + fTd + "-" + u + "-" + both;
  } catch(e){ return "E" + (e.name || ""); }
}
