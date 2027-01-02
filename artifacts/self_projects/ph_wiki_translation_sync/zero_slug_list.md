# ⚠ 已作废部分条目 → 见 `coverage_correction_zlang_2027_01_02.md`

> **2027-01-02 13:2x 交叉核验**：本名单 62 条里有 **10 条其实已有译文**（换「en 页链接」口径抓到的），
> 原因：8 条译文页缺 `original` 字段、2 条因大写 slug 被 `original` 位图 `.toLowerCase()` 判失配。
> 修正后 = **51 条确认零 + 1 条未定（ocr-tutorial，站上 404）**。
> 剔除：#4 calibrating-radiocarbon-dates-r、#11 corpus-analysis-voyant-tools、#13 correspondence-analysis-in-R、
> #20 designing-database-nodegoat、#21 digital-exhibition-collectionbuilder、#23 encoding-texts-tei-1、
> #28 generating-an-ordered-data-set-from-an-OCR-text-file、#38 introduction-map-warper、
> #42 linked-open-data-wikidata、#49 sentiment-analysis-syuzhet。

# 零翻译名单：en/lessons 128 篇里 es/fr/pt 均无译文 的 62 篇（**旧口径，已部分作废**）

时点：2027-01-02 12:0x CST ｜ 项目 [project-id]
来源：`problems/zt_00..30.html`（31 片，每片 ≤88 字符，经 eye.interactive_probe 抛错带回）
原始切片读数：`zero_slugs_raw.txt`（原样，可复核）
一致性：切片拼接 62 条、无重复、严格按 en/lessons 排序（index 序）⇒ 与 `coverage_by_original.md` 的并集补集 62 吻合。

1. applied-archival-downloading-with-wget
2. beginners-guide-to-twitter-data
3. building-3d-environments-threejs-pt-1
4. building-3d-environments-threejs-pt-2
5. calibrating-radiocarbon-dates-r
6. choropleth-maps-python-folium
7. cleaning-ocrd-text-with-regular-expressions
8. clustering-visualizing-word-embeddings
9. collaborative-blog-with-jekyll-github
10. common-similarity-measures
11. computer-vision-deep-learning-pt2
12. corpus-analysis-voyant-tools
13. corpus-analysis-with-spacy
14. correspondence-analysis-in-R
15. creating-apis-with-python-and-flask
16. creating-guis-in-python-for-digital-humanities-projects
17. creating-mobile-augmented-reality-experiences-in-unity
18. crowdsourced-data-normalization-with-pandas
19. dealing-with-big-data-and-network-analysis-using-neo4j
20. designing-a-timeline-tabletop-simulator
21. designing-database-nodegoat
22. digital-exhibition-collectionbuilder
23. displaying-georeferenced-map-knightlab-storymap-js
24. encoding-texts-tei-1
25. exploring-archived-web-solrwayback
26. facial-recognition-ai-python
27. fetch-and-parse-data-with-openrefine
28. finding-places-world-historical-gazetteer
29. generating-an-ordered-data-set-from-an-OCR-text-file
30. geoparsing-text-with-edinburgh
31. geospatial-data-analysis
32. gravity-model
33. iiif-images-and-manifests-github
34. image-classification-neural-networks
35. installing-omeka
36. interactive-data-visualization-dashboard
37. interactive-text-games-using-twine
38. interrogating-national-narrative-gpt
39. introduction-map-warper
40. introduction-to-populating-a-website-with-api-data
41. json-and-jq
42. linear-regression
43. linked-open-data-wikidata
44. logistic-regression
45. mapping-with-python-leaflet
46. naive-bayesian
47. ocr-tutorial
48. ocr-with-google-vision-and-tesseract
49. reverse-engineering-born-digital-artefacts
50. sentiment-analysis-syuzhet
51. simulating-historical-communication-networks-python
52. space-place-gazetteers
53. teach-history-and-languages-with-strategy-game
54. text-mining-with-extracted-features
55. text-mining-youtube-comments
56. transcribing-handwritten-text-with-python-and-azure
57. transliterating
58. understanding-creating-word-embeddings
59. using-javascript-to-create-maps
60. visualizing-with-bokeh
61. wikidata-for-historical-research
62. working-with-batches-of-pdf-files

## 备注（诚实边界）

- 名单是「并集补集」的 62 条；每条的含义是：该 en slug 在 es/fr/pt 三语已发表目录里**都没有任何一篇** front matter `original` 指到它。
- 不排除「译文存在但 `original` 字段错/缺」的情况：本轮另测出 es 22 篇 / fr 7 篇 / pt 5 篇无 `original`、fr 3 / pt 6 篇 `original` 失配（见 coverage_by_original.md §1）。
  那 43 篇（22+7+5+3+6）里有译文却未被计入位图 ⇒ 真实「零翻译」可能比 62 少。**这是下一步要量化的上界误差**。
- 名单文本由 31 次 probe 逐片带回、拼接得到，非自动化覆盖全量（无 API 单次可返回 62 条 slug 的通道）。
