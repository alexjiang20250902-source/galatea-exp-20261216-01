// probe3: what is inside arXiv HTML figures that carry no <img>?
// dump (a) tag-name signature of direct children, (b) class names for the first few
function norm(s){ return (s||"").replace(/\s+/g," ").trim(); }

function sig(el, depth){
  if (depth === 0) return "";
  var out = [], ch = el.children;
  for (var i=0;i<ch.length && i<6;i++){
    var t = ch[i].tagName.toLowerCase();
    out.push(t);
  }
  return out.join(",");
}
function clsOf(el){
  var c = el.getAttribute("class") || "";
  return c.replace(/\s+/g,".").slice(0, 24);
}

function figprobe3(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var raw = x.responseText || "";
    if (raw.length < 2000) return "tiny";
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var fs = doc.querySelectorAll("figure");
    var parts = [], k = 0;
    for (var i=0;i<fs.length;i++){
      var f = fs[i];
      var hasImg = !!f.querySelector("img");
      var hasObj = !!f.querySelector("object,iframe,embed,canvas");
      var hasTab = !!f.querySelector("table");
      var hasM = !!f.querySelector("math");
      if (hasImg || hasObj || hasTab || hasM) continue;
      if (k >= 3) break;
      // direct-child signature + class of first child
      var d = sig(f, 1);
      var fch = f.children.length ? clsOf(f.children[0]) : "-";
      parts.push("[" + d + "|" + fch + "]");
      k++;
    }
    return "F " + id + " none=" + k + " " + parts.join(" ");
  } catch(e){ return "E" + (e.name || ""); }
}
