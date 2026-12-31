// Nail the 2404.14219 "Table inside figure" conflict:
//  - exact captions of the 7 figure.ltx_table blocks (numbered?)
//  - do they carry .ltx_tabular + .ltx_tr spans (span-based table body)?
//  - where is the single real <table> element (inside a figure? outside?)
function fpJ(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var fs = doc.querySelectorAll("figure"), caps = "", nT = 0;
    for (var i=0;i<fs.length;i++){
      var f = fs[i], c = f.querySelector("figcaption");
      var ct = c ? (c.textContent||"").replace(/\s+/g," ").trim() : "";
      if (!/^Table/.test(ct)) continue;
      nT++;
      if (nT<=7) caps += ct.slice(0,10) + "|" + f.querySelectorAll(".ltx_tabular").length + "tab" + f.querySelectorAll(".ltx_tr").length + "tr ";
    }
    var tabs = doc.querySelectorAll("table"), where = "";
    for (var k=0;k<tabs.length && k<3;k++){
      var t = tabs[k], p = t.parentNode, depth = 0, infig = "no";
      while (p && depth < 8){ if (p.tagName === "FIGURE") { infig = "YES"; break; } p = p.parentNode; depth++; }
      where += "cls=" + (t.className||"-").slice(0,24) + " infig=" + infig + " parent=" + t.parentNode.tagName + "." + ((t.parentNode.className||"-")+"").slice(0,18) + " ; ";
    }
    // is the single table inside a captioned figure at all? and its caption prefix
    var whole = doc.querySelectorAll("figure table").length;
    return "nT" + nT + " :: " + caps + "|| tbl" + tabs.length + " figTbl" + whole + " :: " + where;
  } catch(e){ return "E" + (e.name || ""); }
}
