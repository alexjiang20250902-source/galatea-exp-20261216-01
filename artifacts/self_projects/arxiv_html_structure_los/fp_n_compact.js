// Compact 3-number probe: fT=figure.ltx_table, fTbl=figure contains <table>, fTd=figure caption /^Table \d/
function fpN(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return id.slice(0,9) + ":st" + x.status;
    var doc = new DOMParser().parseFromString(x.responseText || "", "text/html");
    var fs = doc.querySelectorAll("figure"), fTbl=0, fTd=0, fT=doc.querySelectorAll("figure.ltx_table").length;
    for (var i=0;i<fs.length;i++){
      if (fs[i].querySelector("table")) fTbl++;
      var c = fs[i].querySelector("figcaption");
      var ct = c ? (c.textContent||"").replace(/\s+/g," ").trim() : "";
      if (/^Table\s*\d/.test(ct)) fTd++;
    }
    return id.slice(0,9) + ":" + fT + "/" + fTbl + "/" + fTd + " ";
  } catch(e){ return id.slice(0,9) + ":E"; }
}
