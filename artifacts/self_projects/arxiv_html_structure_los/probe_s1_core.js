// S1 compact: gold standard = this HTML's own <td>/<th> cell strings.
// After flattening to plain text (textContent, whitespace-normalised), can a
// whitespace-tokenising retriever still recover a cell as ONE standalone token?
function s1line(id){
  function norm(s){ return (s||"").replace(/\s+/g," ").trim(); }
  var x = new XMLHttpRequest();
  x.open("GET", "https://arxiv.org/html/" + id, false);
  x.send(null);
  if (x.status !== 200) return "st" + x.status;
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
  var cN=0,cHit=0,nN=0,nHit=0,mN=0,mHit=0;
  for (var i=0;i<cells.length;i++){
    var t = norm(cells[i].textContent);
    if (t.length < 2) continue;
    cN++; var ex = !!seen[t]; if (ex) cHit++;
    if (/\d/.test(t)) { nN++; if (ex) nHit++; }
    if (t.indexOf(" ") > 0) { mN++; if (ex) mHit++; }
  }
  var hs = doc.querySelectorAll("h1,h2,h3,h4,h5,h6"), hN=0, hSub=0;
  for (var i=0;i<hs.length;i++){
    var ht = norm(hs[i].textContent); if (!ht) continue;
    hN++; if (flat.indexOf(ht) >= 0) hSub++;
  }
  var pc = function(a,b){ return b ? Math.round(100*a/b) : -1; };
  var k = id.slice(0,4).replace(".","");
  return k
    + " c" + cN + "e" + pc(cHit,cN)
    + " n" + nN + "e" + pc(nHit,nN)
    + " m" + mN + "e" + pc(mHit,mN)
    + " h" + hN + "s" + pc(hSub,hN)
    + " t" + toks.length + " f" + fused;
}
