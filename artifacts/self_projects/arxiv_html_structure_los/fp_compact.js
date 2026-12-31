// Compact roll-up of fig_probe_multi.js results: one short token per paper
// token = idx "=" n,i,w,o,m,t   (figure count, has-img, caption starts "Figure N", none, math, table)
// plus a range-level D/Z flag = total figures whose caption appears >=2x / 0x in flat text.
// Rationale: eye.interactive_probe's error channel truncates near 108 chars, so field names are dropped.
function fpC(id){
  var r = fpOne(id);
  if (r.charAt(0) !== "n") return "!" + r.slice(0, 6);
  var m = r.match(/n(\d+) i(\d+) a(\d+) c(\d+) d(\d+) z(\d+) w(\d+) o(\d+) m(\d+) t(\d+)/);
  if (!m) return "?";
  var v = [m[1], m[2], m[7], m[8], m[9], m[10]];
  return v.join(",") + "/" + m[5] + m[6];
}

function fpCRange(ids, lo, hi){
  var out = [], dsum = 0, zsum = 0;
  for (var i = lo; i < hi && i < ids.length; i++){
    var t = fpC(ids[i]);
    out.push(i + "=" + t);
  }
  return lo + "-" + (hi - 1) + " " + out.join(" ");
}
