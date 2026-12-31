// S2 scan core: for each candidate arXiv id, get HTML via sync XHR (file:// page,
// cross-origin read already proven to work), then produce a compact metrics line.
function s1line(id){
  function norm(s){ return (s||"").replace(/\s+/g," ").trim(); }
  var x = new XMLHttpRequest();
  x.open("GET", "https://arxiv.org/html/" + id, false);
  x.send(null);
  if (x.status !== 200) return id.slice(0,10) + " st" + x.status;
  var doc = new DOMParser().parseFromString(x.responseText || "", "text/html");
  var clone = doc.body.cloneNode(true);
  var kill = clone.querySelectorAll("script,style,nav,header,footer");
  for (var i=0;i<kill.length;i++) kill[i].parentNode.removeChild(kill[i]);
  var flat = norm(clone.textContent);
  var toks = flat.split(" ");
  var seen = {}; for (var i=0;i<toks.length;i++) seen[toks[i]] = 1;
  var fused = 0;
  for (var i=0;i<toks.length;i++) if (/[A-Za-z]\d|\d[A-Za-z]/.test(toks[i])) fused++;

  var cells = doc.querySelectorAll("td, th");
  var cN=0,cHit=0,nN=0,nHit=0;
  for (var i=0;i<cells.length;i++){
    var t = norm(cells[i].textContent);
    if (t.length < 2) continue;
    cN++; var ex = !!seen[t]; if (ex) cHit++;
    if (/\d/.test(t)) { nN++; if (ex) nHit++; }
  }
  var rows = doc.querySelectorAll("tr");
  var glue = 0;
  for (var i=0;i<rows.length;i++){
    var cs = rows[i].children, prev = "";
    for (var j=0;j<cs.length;j++){
      var ct = norm(cs[j].textContent); if (!ct) continue;
      if (prev){ var a=prev.charAt(prev.length-1), b=ct.charAt(0);
        if (/[A-Za-z0-9]/.test(a) && /[A-Za-z0-9]/.test(b)) glue++; }
      prev = ct;
    }
  }
  var pc = function(a,b){ return b ? Math.round(100*a/b) : -1; };
  return id
    + " T" + doc.querySelectorAll("table").length
    + " M" + doc.querySelectorAll("math").length
    + " c" + cN + "e" + pc(cHit,cN)
    + " n" + nN + "e" + pc(nHit,nN)
    + " g" + glue
    + " t" + toks.length
    + " f" + fused;
}
