// Cross-tab: does the caption PREFIX tell you whether a <figure> block is a figure or a table?
// (earlier note claimed "按 caption 前缀判断这是图还是表可行" — this is the 10-paper test)
// per paper token: tb/tw  fw/fwt  ot   with n prepended when read via fpX
//   tb  = figures containing <table>
//   tw  = ... of those, caption starts with "Table"
//   fw  = figures whose caption starts with "Figure N"
//   fwt = ... of those, ALSO contain <table>
//   ot  = caption starts with neither "Figure" nor "Table" (e.g. Algorithm / Listing)
function fpX(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    if (raw.length < 2000) return "tiny";
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var fs = doc.querySelectorAll("figure");
    var tb=0, tw=0, fw=0, fwt=0, ot=0, n=fs.length;
    for (var i=0;i<n;i++){
      var f = fs[i], hasT = !!f.querySelector("table");
      var c = f.querySelector("figcaption");
      var ct = c ? (c.textContent||"").replace(/\s+/g," ").trim() : "";
      if (hasT) tb++;
      if (/^Table/.test(ct)) { if (hasT) tw++; }
      if (/^Figure\s*\d/.test(ct)) { fw++; if (hasT) fwt++; }
      if (ct && !/^(Figure|Table)/.test(ct)) ot++;
    }
    return n + " " + tb + "/" + tw + " " + fw + "/" + fwt + " " + ot;
  } catch(e){ return "E" + (e.name || ""); }
}
function fpXRange(ids, lo, hi){
  var out = [];
  for (var i=lo;i<hi && i<ids.length;i++) out.push(i + ":" + fpX(ids[i]));
  return "X " + out.join(" ; ");
}
