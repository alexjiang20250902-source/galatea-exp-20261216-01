// 2404.14219: what tag carries .ltx_tabular (144 of them vs only 1 <table>)?
// compact: tag histogram of .ltx_tabular, plus how many of the 7 "Table N" figures have .ltx_tabular
function fpM(id){
  try {
    var x = new XMLHttpRequest();
    x.open("GET", "https://arxiv.org/html/" + id, false); x.send(null);
    if (x.status !== 200) return "st" + x.status;
    var doc = new DOMParser().parseFromString(x.responseText || "", "text/html");
    var all = doc.querySelectorAll(".ltx_tabular"), h = {};
    for (var i=0;i<all.length;i++){ var t = all[i].tagName; h[t] = (h[t]||0)+1; }
    var s = ""; for (var k in h) s += k + ":" + h[k] + " ";
    var tabs = doc.querySelectorAll("table"), tf = 0;
    for (var j=0;j<tabs.length;j++){
      var p = tabs[j], d = 0;
      while (p && d < 12){ if (p.tagName === "FIGURE"){ tf++; break; } p = p.parentNode; d++; }
    }
    var fs = doc.querySelectorAll("figure"), figsWithLTX = 0;
    for (var q=0;q<fs.length;q++) if (fs[q].querySelector(".ltx_tabular")) figsWithLTX++;
    return "ltxTab " + all.length + " {" + s + "} table" + tabs.length + " tblInFig" + tf + " figsWithLtx" + figsWithLTX;
  } catch(e){ return "E" + (e.name || ""); }
}
