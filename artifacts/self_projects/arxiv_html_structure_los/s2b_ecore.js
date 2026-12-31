// S2-b loose-link recheck: for external http(s) links, compare 3 criteria of
// "the URL survives in the flattened text":
//   strict = whole href substring in flat
//   host   = hostname (minus www.) substring in flat
//   deep   = host + first path segment
// returns id ext=.. strict=.. host=.. deep=..
function eloosen(id){
  try {
    var doc = gfetch(id); if (!doc) return id + " fetchfail";
    var flat = gflat(doc);
    var as = doc.querySelectorAll("a[href]"), ext=0, st=0, ho=0, dp=0;
    for (var i=0;i<as.length;i++){
      var h = as[i].getAttribute("href") || "";
      if (!/^https?:\/\//.test(h)) continue;
      ext++;
      var bare = h.replace(/^https?:\/\//,"").replace(/\/$/,"");
      if (flat.indexOf(bare) >= 0) st++;
      var host = bare.split("/")[0].replace(/^www\./,"");
      if (host && flat.indexOf(host) >= 0) ho++;
      var segs = bare.split("/");
      if (segs.length > 1 && segs[1]) {
        var d1 = host + "/" + segs[1];
        if (flat.indexOf(d1) >= 0 || flat.indexOf(host) >= 0) dp++;
      }
    }
    return id.slice(-5) + " ext" + ext + " s" + st + " h" + ho + " p" + dp;
  } catch(e){ return "E" + (e.name||""); }
}
