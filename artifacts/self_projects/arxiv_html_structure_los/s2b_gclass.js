// S2-b g-classifier: for one arXiv id, count fused-pair candidates and split them
// into D (digit-digit boundary, i.e. numeric adjacency noise) vs W (word-ish boundary).
// Prints up to 4 W examples with context, plus up to 2 D examples.
function gclass(id){
  try {
    var doc = gfetch(id); if (!doc) return id + " fetchfail";
    var flat = gflat(doc);
    var rows = doc.querySelectorAll("tr"), g=0, D=0, W=0, wEx=[], dEx=[];
    for (var i=0;i<rows.length;i++){
      var cs = rows[i].children, prev = "";
      for (var j=0;j<cs.length;j++){
        var t = gnorm(cs[j].textContent); if (!t) continue;
        if (prev){
          var probe = prev.slice(-6) + t.slice(0,6);
          var idx = flat.indexOf(probe);
          if (idx >= 0){
            g++;
            var bent = /[0-9]$/.test(prev) && /^[0-9]/.test(t);
            var ctx = flat.slice(Math.max(0,idx-10), idx+probe.length+8).replace(/\n/g," ");
            if (bent) { D++; if (dEx.length<2) dEx.push("[" + prev.slice(-8) + "|" + t.slice(0,8) + "] " + ctx); }
            else { W++; if (wEx.length<4) wEx.push("[" + prev.slice(-8) + "|" + t.slice(0,8) + "] " + ctx); }
          }
        }
        prev = t;
      }
    }
    return id + " g=" + g + " D=" + D + " W=" + W
      + (wEx.length ? " || W: " + wEx.join(" ; ") : " || W: none")
      + (dEx.length ? " || D: " + dEx.join(" ; ") : "");
  } catch(e){ return "E" + (e.name||""); }
}
