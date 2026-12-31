// Follow-up: in 2404.14219, 7 <figure> have figcaption starting with "Table" but contain NO <table> and NO <img>.
// What are those blocks actually? Dump child tag/class skeleton + global table counts.
function fpH(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var T = doc.querySelectorAll("table").length;
    var Tcls = doc.querySelectorAll(".ltx_table").length;
    var Tfig = doc.querySelectorAll("figure.ltx_table").length;
    var Tout = 0;
    var fs = doc.querySelectorAll("figure");
    var out = "";
    for (var i=0;i<fs.length;i++){
      var f = fs[i], c = f.querySelector("figcaption");
      var ct = c ? (c.textContent||"").replace(/\s+/g," ").trim() : "";
      if (/^Table/.test(ct)) {
        Tout++;
        var kids = [];
        for (var j=0;j<f.children.length;j++){ var k=f.children[j]; kids.push(k.tagName + "." + (k.className||"-")); }
        if (Tout<=2) out += " | " + ct.slice(0,16) + " => " + kids.join(",");
      }
    }
    return "tbl" + T + " ltxT" + Tcls + " figT" + Tfig + " Tout" + Tout + " rawHas<table" + (raw.match(/<table/g)||[]).length + out;
  } catch(e){ return "E" + (e.name || ""); }
}
