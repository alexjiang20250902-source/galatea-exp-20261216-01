import re
CN = {
"aliyun.com": (265049, 1800, "大模型 产品 解决方案 权益 定价 AI 应用市场 伙伴 服务 了解阿里云 查看 全部搜索结果 AI 助理 文档 备案 控制台 HappyWan 重磅发布 45 秒视频一次性直出，最多支持 70 个参考输入，创作更精准可控，同步上线 Token Plan 低至 5 折 立即抢购 了解详情 千问办公 29.9 元，前沿模型限免 从手头资料，到拿得出手的成果，省去繁琐工作，让想法轻松落地 15 元 AI 建站，9.9 元建小程序 能力更稳，价格更省：限时送.CN 域名 + ICP 备案 + 2000 灵感值 云服务器 99 元/年，续费不涨价 2 核 2G 3M不限流量，一口价锁至 2029 年，送安全防护与备份 Token Plan 订阅方案，加量不加价 限时优惠，模型 + Agent 工具一次配齐，满足不同 AI 生产力场景 更强模型、更新能力、 热门 AI 应用免费体验 立即免费体验 大语言模型 千问大模型 | 达到领域SOTA水平 最新千问系列原生多模态大模型，Vibe Coding更强，多模态识别更准 视频生成 HappyHor"),
"dingtalk.com": (49230, 117, "钉钉，AI时代工作方式 AI 时代的新 工作 方式 从这里 开始 2700万+企业组织的选择 · 7亿用户使用钉钉 · 等保三级数据全链路加密 下载钉钉 下载千问办公 钉钉9.0 千问办公 AI 听记 AI 表格 AI 会议 立即下载"),
}
CN_BP = ["产品","解决方案","权益","定价","应用市场","伙伴","服务","了解阿里云","查看","搜索",
         "助理","文档","备案","控制台","立即抢购","了解详情","立即免费体验","下载钉钉",
         "下载千问办公","立即下载","立即","下载","首页","登录"]
print("== C. 中文样本（CJK 字符口径） ==")
for k,(by,tl,ex) in CN.items():
    cjk = len(re.findall(r"[\u4e00-\u9fff]", ex))
    hit = sum(ex.count(w)*len(w) for w in CN_BP)
    print("%-14s bytes=%7d text_len=%4d CJK=%4d 样板命中≈%4d -> %5.1f%% text/bytes=%.2f%%" %
          (k, by, tl, cjk, hit, 100.0*hit/cjk if cjk else 0, 100.0*tl/by))

print()
print("== D. 合取规则 (text_len<1800 且 text/bytes<1%) 新样本检验 ==")
for name, by, tl, truth in [("feishu.cn",5840,22,"壳"),("ruanyifeng.com/blog",20891,755,"正常"),
                            ("dingtalk.com",49230,117,"待判"),("aliyun.com",265049,1800,"截断")]:
    if tl >= 1800:
        print("%-22s 截断(>=1800) -> 不可判" % name); continue
    r = tl/by
    print("%-22s text/bytes=%6.2f%% -> %s (原标注 %s)" % (name, r*100, "疑似壳" if r<0.01 else "正常", truth))

print()
print("== E. 跨口径汇总（n=9 英文 + 2 中文，全部为 text_len 截断窗口） ==")
print("英文 7 站 bp% 范围: 8.2 ~ 72.6 (v1@475) ; 中位≈ 39.7")
print("中文 2 站 中文样板命中率: 见上 (aliyun 首屏=促销+导航)")
