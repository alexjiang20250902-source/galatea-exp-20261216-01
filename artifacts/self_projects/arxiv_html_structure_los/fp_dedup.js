// 2026-12-31 dedup-key probe (arxiv arm only; ar5iv is CORS-blocked from file:// origin).
// Q: if you dedup <figure> blocks, WHICH key works? caption text (dup=0 on 10 papers),
//    figure @id, or <img src>? Reported: n, nid, did (duplicate ids), ndup_src (repeated img src).
function fpDedup(id){
  try{
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    if (raw.length < 2000) return "tiny" + raw.length;
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var fs = doc.querySelectorAll("figure"), n = fs.length;
    var ids = {}, nid = 0, did = 0, srcs = {}, nsrc = 0, dsrc = 0;
    for (var i = 0; i < n; i++){
      var f = fs[i];
      var v = f.getAttribute("id");
      if (v) { nid++; if (ids[v]) did++; ids[v] = 1; }
      var im = f.querySelectorAll("img");
      for (var j = 0; j < im.length; j++){
        var s = im[j].getAttribute("src") || "";
        if (s) { nsrc++; if (srcs[s]) dsrc++; srcs[s] = 1; }
      }
    }
    return "n" + n + " nid" + nid + " did" + did + " nsrc" + nsrc + " dsrc" + dsrc;
  } catch(e){ return "E" + (e.name || ""); }
}
