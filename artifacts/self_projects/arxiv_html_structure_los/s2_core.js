// S2 batch scanner (compact output for the probe's ~105-char error channel).
function s2ids(){
  var x = new XMLHttpRequest();
  x.open("GET", "https://arxiv.org/html/2411.02959v2", false);
  x.send(null);
  var raw = x.responseText || "";
  var seen = {}, ids = [];
  var re = /arXiv:\s*(\d{4}\.\d{4,5})/g, m;
  while ((m = re.exec(raw))) { if (!seen[m[1]]) { seen[m[1]] = 1; ids.push(m[1]); } }
  var re2 = /arxiv\.org\/(?:abs|html|pdf)\/(\d{4}\.\d{4,5})/g;
  while ((m = re2.exec(raw))) { if (!seen[m[1]]) { seen[m[1]] = 1; ids.push(m[1]); } }
  return ids;
}

// one compact token per paper, no id: T.. M.. c<cell><exact%> n<numcell><exact%> g.. k..
function s2tok(id){
  var x = new XMLHttpRequest();
  try { x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null); }
  catch(e){ return "XHR"; }
  if (x.status !== 200) return "st" + x.status;
  var raw = x.responseText || "";
  if (raw.length < 2000) return "tiny" + raw.length;
  var doc = new DOMParser().parseFromString(raw, "text/html");
  function norm(s){ return (s||"").replace(/\s+/g," ").trim(); }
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
  var rows = doc.querySelectorAll("tr"), glue = 0;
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
  return "T" + doc.querySelectorAll("table").length
    + " M" + doc.querySelectorAll("math").length
    + " c" + cN + "e" + pc(cHit,cN)
    + " n" + nN + "e" + pc(nHit,nN)
    + " g" + glue
    + " k" + Math.round(raw.length/1000)
    + " f" + fused;
}

// slice of tokens: "i:toke i:toke ..."
function s2pack(lo, hi){
  var ids = s2ids();
  var out = [];
  for (var i=lo; i<hi && i<ids.length; i++) out.push(i + ":" + s2tok(ids[i]));
  return out.join(" ");
}
