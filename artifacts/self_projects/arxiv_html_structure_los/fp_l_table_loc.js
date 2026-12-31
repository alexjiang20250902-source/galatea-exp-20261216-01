// Where is the single real <table> in 2404.14219? inside a figure? caption prefix?
function fpL(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var doc = new DOMParser().parseFromString(x.responseText || "", "text/html");
    var tabs = doc.querySelectorAll("table"), out = "";
    for (var k=0;k<tabs.length;k++){
      var t = tabs[k], p = t, infig = "no", cap = "-", d = 0;
      while (p && d < 12){
        if (p.tagName === "FIGURE"){ infig = "Y"; var c = p.querySelector("figcaption"); cap = c ? (c.textContent||"").replace(/\s+/g," ").trim().slice(0,12) : "nocap"; break; }
        p = p.parentNode; d++;
      }
      out += "tbl" + k + " cls=" + ((t.className||"-")+"").slice(0,14) + " infig=" + infig + " near=" + t.parentNode.tagName + " cap=" + cap + " ; ";
    }
    // also: among the 7 table-figures, are captions numbered? list first tokens
    var fs = doc.querySelectorAll("figure"), cnt = 0, bad = "", nums = "";
    for (var i=0;i<fs.length;i++){
      var f = fs[i], c = f.querySelector("figcaption");
      var ct = c ? (c.textContent||"").replace(/\s+/g," ").trim() : "";
      if (/^Table/.test(ct)) { cnt++; var m = ct.match(/^Table\s*(\d+)/); nums += (m ? m[1] : "X") + ","; }
    }
    return out + " || tableCaps" + cnt + " nums[" + nums + "]";
  } catch(e){ return "E" + (e.name || ""); }
}
