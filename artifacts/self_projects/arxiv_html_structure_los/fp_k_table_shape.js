// Cross-paper: how many <figure> are table logical blocks (class ltx_table / caption "Table N"),
// and how faithful is `querySelector('table')` as a table detector?
// returns: fT=figure.ltx_table, fTbl=figures containing <table>, fTd=figures with /^Table \d/ caption,
//          fTab=figures containing .ltx_tabular, nTab=doc .ltx_tabular count
function fpK(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return id + ":st" + x.status;
    var doc = new DOMParser().parseFromString(x.responseText || "", "text/html");
    var fs = doc.querySelectorAll("figure");
    var fTbl=0, fTd=0, fTab=0, fT=doc.querySelectorAll("figure.ltx_table").length;
    for (var i=0;i<fs.length;i++){
      var f = fs[i];
      if (f.querySelector("table")) fTbl++;
      if (f.querySelector(".ltx_tabular")) fTab++;
      var c = f.querySelector("figcaption");
      var ct = c ? (c.textContent||"").replace(/\s+/g," ").trim() : "";
      if (/^Table\s*\d/.test(ct)) fTd++;
    }
    return id + " fT" + fT + " fTbl" + fTbl + " fTd" + fTd + " fTab" + fTab + " nTab" + doc.querySelectorAll(".ltx_tabular").length;
  } catch(e){ return id + ":E" + (e.name || ""); }
}
