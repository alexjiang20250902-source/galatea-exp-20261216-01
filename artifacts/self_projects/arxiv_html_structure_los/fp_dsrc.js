// follow-up on dsrc=2 in 2407.21783: which two <figure> blocks share the same <img src>?
// returns: "D<srcTail> in <id1>+<id2> | nimgfig=<k>" (short enough for the error channel)
function fpDS(id){
  try{
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var doc = new DOMParser().parseFromString(x.responseText || "", "text/html");
    var fs = doc.querySelectorAll("figure"), seen = {}, out = [], k = 0;
    for (var i = 0; i < fs.length; i++){
      var im = fs[i].querySelectorAll("img");
      if (!im.length) continue;
      k++;
      for (var j = 0; j < im.length; j++){
        var s = im[j].getAttribute("src") || "";
        if (seen[s]) out.push((seen[s]).slice(-14) + "+" + (s.slice(-14)) + "(" + fs[i].getAttribute("id") + ")");
        else seen[s] = (fs[i].getAttribute("id") || "noid");
      }
    }
    return "k" + k + " " + out.join(" ; ").slice(0, 70);
  } catch(e){ return "E" + (e.name || ""); }
}
