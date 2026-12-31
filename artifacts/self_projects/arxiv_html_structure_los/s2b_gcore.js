// S2-b fused-pair sampler: for one arXiv id, print a few contexts where
// prev-cell tail + next-cell head was found inside the flattened text,
// so we can tell a TRUE glue (word runs together) from digit adjacency noise.
function gfetch(id){
  var x = new XMLHttpRequest();
  x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
  if (x.status !== 200) return null;
  return new DOMParser().parseFromString(x.responseText || "", "text/html");
}
function gnorm(s){ return (s||"").replace(/\s+/g," ").trim(); }
function gflat(doc){
  var cl = doc.body.cloneNode(true);
  var k = cl.querySelectorAll("script,style,nav,header,footer");
  for (var i=0;i<k.length;i++) k[i].parentNode.removeChild(k[i]);
  return gnorm(cl.textContent);
}
function gsamp(id, maxn){
  try {
    var doc = gfetch(id); if (!doc) return id + " fetchfail";
    var flat = gflat(doc);
    var rows = doc.querySelectorAll("tr"), found = [];
    for (var i=0;i<rows.length && found.length<maxn;i++){
      var cs = rows[i].children, prev = "";
      for (var j=0;j<cs.length;j++){
        var t = gnorm(cs[j].textContent); if (!t) continue;
        if (prev){
          var probe = prev.slice(-6) + t.slice(0,6);
          var idx = flat.indexOf(probe);
          if (idx >= 0){
            var bent = /[0-9]$/.test(prev.slice(-1)) && /^[0-9]/.test(t.slice(0,1));
            found.push("[" + (bent?"D":"W") + "]" + prev.slice(-10) + "@" + t.slice(0,10)
              + " <" + flat.slice(Math.max(0,idx-12), idx+18) + ">");
          }
        }
        prev = t;
      }
    }
    return id + " n=" + found.length + " :: " + found.join(" ; ");
  } catch(e){ return "E" + (e.name||""); }
}
