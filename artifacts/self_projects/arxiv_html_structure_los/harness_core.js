// arXiv HTML -> plain text structure-loss harness (sync XHR, file:// page)
// Exposes runPaper(id) and buildReport(); page sets window.SLOT then calls emit().

function norm(s){ return (s||"").replace(/\s+/g," ").trim(); }

function runPaper(id){
  var out = {id:id};
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false);
    x.send(null);
    if (x.status !== 200){ out.err = "st=" + x.status; return out; }
    var raw = x.responseText || "";
    var doc = new DOMParser().parseFromString(raw, "text/html");
    var q = function(s){ return doc.querySelectorAll(s).length; };

    var clone = doc.body.cloneNode(true);
    var kill = clone.querySelectorAll("script,style,nav,header,footer");
    for (var i=0;i<kill.length;i++) kill[i].parentNode.removeChild(kill[i]);
    var flat = norm(clone.textContent);

    // RETRACTED 2026-12-31: this "glue" counter only tested char classes
    // (alnum end + alnum start) and never verified the two cells are actually
    // concatenated in the flattened text. Re-check on paper A: 316 candidates,
    // 0 truly fused; source HTML has 379 `</td>\s+<td` and 0 `</td><td`.
    // Use xp_core.js (trueFused = prev.slice(-6)+cur.slice(0,6) found in flat).
    // Kept only as an error trace -- do NOT quote glue/glr as a loss signal.
    var rows = doc.querySelectorAll("tr"), cells=0, glue=0;
    for (var i=0;i<rows.length;i++){
      var cs = rows[i].children, prev=null;
      for (var j=0;j<cs.length;j++){
        var t = norm(cs[j].textContent); if(!t) continue; cells++;
        if (prev!==null){
          var a=prev.charAt(prev.length-1), b=t.charAt(0);
          if(/[A-Za-z0-9]/.test(a) && /[A-Za-z0-9]/.test(b)) glue++;
        }
        prev = t;
      }
    }
    // math: MathML annotation (TeX) vs alttext, presence in flat text
    var ms = doc.querySelectorAll("math"), annN=0, altN=0, annIn=0, altIn=0, annCh=0;
    for (var i=0;i<ms.length;i++){
      var an = ms[i].querySelector("annotation");
      if (an){ annN++; var at=norm(an.textContent); annCh+=at.length; if(at && flat.indexOf(at)>=0) annIn++; }
      var alt = ms[i].getAttribute("alttext");
      if (alt){ altN++; if (flat.indexOf(norm(alt))>=0) altIn++; }
    }
    // links: url presence in flat text
    var as = doc.querySelectorAll("a[href]"), urlIn=0;
    for (var i=0;i<as.length;i++){ var h=as[i].getAttribute("href"); if(h && flat.indexOf(h)>=0) urlIn++; }
    // headings: text presence (levels are lost by definition)
    var hs = doc.querySelectorAll("h1,h2,h3,h4,h5,h6"), hmiss=0;
    for (var i=0;i<hs.length;i++){ var ht=norm(hs[i].textContent); if(ht && flat.indexOf(ht)<0) hmiss++; }
    // invisible chars left in flat text
    var zw=0, inv=0;
    for (var i=0;i<flat.length;i++){
      var c=flat.charCodeAt(i);
      if (c===0x200B||c===0x200C||c===0x200D) zw++;
      if (c===0x2061||c===0x2062||c===0x2063||c===0x2064) inv++;
    }
    // images with alt
    var imgs = doc.querySelectorAll("img"), altImg=0;
    for (var i=0;i<imgs.length;i++) if (imgs[i].getAttribute("alt")) altImg++;
    // figure captions inside flat text
    var fcs = doc.querySelectorAll("figcaption"), fcIn=0;
    for (var i=0;i<fcs.length;i++){ var ct=norm(fcs[i].textContent); if(ct && flat.indexOf(ct)>=0) fcIn++; }

    var denom = Math.max(1, cells - rows.length);
    out.bytes = raw.length; out.flat = flat.length; out.el = q("*");
    out.h = [q("h1"),q("h2"),q("h3"),q("h4"),q("h5"),q("h6")].join("/");
    out.sec = q("section"); out.tbl = q("table"); out.tr = rows.length; out.cell = cells;
    out.glue = glue; out.glr = (glue/denom).toFixed(2);
    out.fig = q("figure"); out.img = imgs.length; out.altImg = altImg; out.fcIn = fcIn;
    out.math = ms.length; out.ann = annN; out.alt = altN; out.annCh = annCh;
    out.annIn = annIn; out.altIn = altIn;
    out.a = as.length; out.urlIn = urlIn;
    out.li = q("li"); out.pre = q("pre"); out.code = q("code");
    out.zw = zw; out.inv = inv; out.hmiss = hmiss;
  } catch(e){ out.err = (e.name||"E"); }
  return out;
}

function fmtPaper(tag, o){
  if (o.err) return tag + " " + o.id + " ERR=" + o.err;
  var L = [];
  L.push(tag + " " + o.id + " bytes=" + o.bytes + " flat=" + o.flat + " el=" + o.el);
  L.push(tag + " h=" + o.h + " sec=" + o.sec + " tbl=" + o.tbl + " tr=" + o.tr + " cell=" + o.cell);
  L.push(tag + " glue=" + o.glue + " glr=" + o.glr + " fig=" + o.fig + " img=" + o.img + " altImg=" + o.altImg + " fcIn=" + o.fcIn);
  L.push(tag + " math=" + o.math + " ann=" + o.ann + " alt=" + o.alt + " annCh=" + o.annCh + " annIn=" + o.annIn + " altIn=" + o.altIn);
  L.push(tag + " a=" + o.a + " urlIn=" + o.urlIn + " li=" + o.li + " pre=" + o.pre + " code=" + o.code + " zw=" + o.zw + " inv=" + o.inv + " hmiss=" + o.hmiss);
  return L.join("\n");
}

var PAPER_IDS = ["2411.02959v2", "2507.02357v1", "2412.16365v1"];
var TAGS = ["A", "B", "C"];

function buildReport(){
  var parts = [];
  for (var i=0;i<PAPER_IDS.length;i++) parts.push(fmtPaper(TAGS[i], runPaper(PAPER_IDS[i])));
  return parts.join("\n");
}
