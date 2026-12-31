// Detail for the 1 mismatch (2405.13576: 6 figures contain <table>, only 5 captions start "Table N")
// and 2310.06825 (figure.ltx_table=2 but 5 figures contain <table>): list their caption prefixes.
function fpO(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var doc = new DOMParser().parseFromString(x.responseText || "", "text/html");
    var fs = doc.querySelectorAll("figure"), out = "";
    for (var i=0;i<fs.length;i++){
      var f = fs[i], hasT = !!f.querySelector("table");
      var c = f.querySelector("figcaption");
      var ct = c ? (c.textContent||"").replace(/\s+/g," ").trim() : "";
      var isTd = /^Table\s*\d/.test(ct);
      if (hasT !== isTd) out += "[" + (hasT?"TBL":"noTbl") + " cls=" + ((f.className||"-")+"").replace("ltx_","") + " ct=" + ct.slice(0,14) + "] ";
    }
    return id.slice(0,9) + " mism=" + out;
  } catch(e){ return "E" + (e.name || ""); }
}
