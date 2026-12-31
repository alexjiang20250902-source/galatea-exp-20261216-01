// compact one-line reporter (<=~120 chars) for interactive_probe error channel
function lineOf(o){
  if (o.err) return o.id + " ERR " + o.err;
  return o.id
    + " k=" + Math.round(o.bytes/1000) + ">" + Math.round(o.flat/1000)
    + " c=" + o.cell + " g=" + o.glue
    + " m=" + o.math + " aIn=" + o.annIn + " lIn=" + o.altIn
    + " u=" + o.urlIn + "/" + o.a
    + " hm=" + o.hmiss + " zw=" + o.zw + " inv=" + o.inv
    + " li=" + o.li + " pre=" + o.pre;
}
