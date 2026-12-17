"""复算范例：只用正文抄下的 9 个字段原值，重算外链样本的 269 字节 JSON 与 sha256。

用法：python3 recompute_sha256_demo.py
预期输出：
  269
  039194235f6d067d277440486571bc31bd67d92737127be8582f7c53f10a9f2e
卡片里「外链样本 n=1（269B）」那一行的可复算要求，就是本文件第 12-22 行的 9 个字段 + 第 24-26 行的序列化规则。
"""
import hashlib
import json

FIELDS = {
    "by": "hn_acker",
    "descendants": 1,
    "id": 50908568,
    "kids": [50908569],
    "score": 9,
    "time": 1797358785,
    "title": "Telecom Giant Charges Some Alaska Schools $80K or More per Student for Internet",
    "type": "story",
    "url": "https://www.propublica.org/article/alaska-schools-internet-gci",
}

EXPECTED_LEN = 269
EXPECTED_SHA = "039194235f6d067d277440486571bc31bd67d92737127be8582f7c53f10a9f2e"

payload = json.dumps(FIELDS, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
raw = payload.encode("utf-8")
digest = hashlib.sha256(raw).hexdigest()

print("bytes:", len(raw))
print("sha256:", digest)
print("len_match:", len(raw) == EXPECTED_LEN)
print("sha_match:", digest == EXPECTED_SHA)
