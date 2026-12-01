<p align="center"><img src="assets/banner.svg" alt="video-agent" width="100%"/></p>

> 这是我做了五个月短视频之后总结出来的 agent，专门用来把内容做成爆款。从 7 月到现在，它帮我在抖音、小红书做了 66 条（最高的一条后台播放 47 万），TikTok 上的英文号和 AI 数字人系列也是它在做。里面每一条规则，都来自我打回的版本或者每周的数据复盘。大多数讲的是什么开头留得住人、什么画面会被限流，也有几条记的是怎么剪都起不来的选题。给它一个选题，它就照这些规则，从稿子一直做到发布文案。

<p align="center"><a href="README.md">English</a> · <b>简体中文</b></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-6E4DE2" alt="MIT"/></a>
  <img src="https://img.shields.io/badge/Remotion-4.0.438-6E4DE2" alt="Remotion"/>
  <img src="https://img.shields.io/badge/Claude%20Code-Skill-143CBE" alt="Claude Code Skill"/>
  <img src="https://img.shields.io/badge/ASR-SenseVoice-7C9CFD" alt="SenseVoice"/>
  <img src="https://img.shields.io/badge/Veo%203.1-数字人-6E4DE2" alt="Veo 3.1"/>
</p>

**全属性的社交媒体视频生成 agent**：一个 Claude Code agent 覆盖社媒账号要用的所有视频形态，包括动效解说、3D 英雄镜头拆解、实拍开场、无口播横屏知识短片、**用 Veo 3.1（Gemini）生成的 AI 数字人系列**、插画角色系列、产品演示和品牌片；9:16 / 3:4 / 16:9 都能出，中英双语。全链路：选题 → 写口播 → 去气口 → 自主判定格式 / 皮肤 / 技术 / 每句镜头手法 → 文字分镜（你确认）→ Remotion / three.js / Veo 出画面 → 节奏体检 / 封面查重 / 平台合规审片 → 渲染 → 发布物料 → 完播曲线回流。2026-07-21 到 11-27 在抖音、小红书发了 **66 支**中文视频，另有 TikTok、YouTube Shorts 英文系列。本仓库是这条生产线的公开版。

> **EN** — An all-round social-media video agent for Claude Code: motion explainers, 3D breakdowns, knowledge films, Veo 3.1 digital humans, illustrated series, product and brand films, for Douyin, Xiaohongshu, TikTok and YouTube. Docs in Chinese, code language-agnostic.

<sub>示例内容为美股/港股投研与投教解读，仅作演示，不构成投资建议。</sub>

<br/>

## 成片

最新的在前，点抖音封面可以打开原帖。

### 抖音 · 小红书（中文竖版）

<table>
<tr>
<td width="25%"><a href="https://www.douyin.com/video/7712799692333108518"><img src="assets/showcase/zh_nvdagov1127.jpg" width="100%"/></a><br/><sub><b>11-27</b> · 美国托底英伟达？ · 实拍开场</sub></td>
<td width="25%"><a href="https://www.douyin.com/video/7712047595945790746"><img src="assets/showcase/zh_dell1125.jpg" width="100%"/></a><br/><sub><b>11-25</b> · 电脑涨价，卖电脑的反而亏 · 实拍开场</sub></td>
<td width="25%"><a href="https://www.douyin.com/video/7711612992202247451"><img src="assets/showcase/zh_nflx1124.jpg" width="100%"/></a><br/><sub><b>11-24</b> · Netflix 越涨价会员越多 · 实拍开场</sub></td>
<td width="25%"><a href="https://www.douyin.com/video/7711321876454280490"><img src="assets/showcase/zh_bf1123.jpg" width="100%"/></a><br/><sub><b>11-23</b> · 黑五的钱进了谁的口袋 · 实拍开场</sub></td>
</tr>
<tr>
<td width="25%"><a href="https://www.douyin.com/video/7709781990454676746"><img src="assets/showcase/zh_thanks1119.jpg" width="100%"/></a><br/><sub><b>11-19</b> · 感恩节这周的美股 · 黑底 3D</sub></td>
<td width="25%"><a href="https://www.douyin.com/video/7706854178546568502"><img src="assets/showcase/zh_cpi1111.jpg" width="100%"/></a><br/><sub><b>11-11</b> · CPI 超预期美股为何跌 · 实拍开场</sub></td>
<td width="25%"><a href="https://www.douyin.com/video/7701534428949974315"><img src="assets/showcase/zh_nvdameta1027.jpg" width="100%"/></a><br/><sub><b>10-28</b> · 英伟达 30 亿入股 Meta · 3D 白衬板</sub></td>
<td width="25%"><a href="https://www.douyin.com/video/7701173666666581289"><img src="assets/showcase/zh_memstock1026.jpg" width="100%"/></a><br/><sub><b>10-27</b> · 三星海力士 3 倍市盈率 · 3D 白衬板</sub></td>
</tr>
</table>

### TikTok（英文，品牌皮肤）

<table>
<tr>
<td width="25%"><img src="assets/showcase/tt_moderna1127.jpg" width="100%"/><br/><sub><b>11-27</b> · Moderna +649% and still −54%</sub></td>
<td width="25%"><img src="assets/showcase/tt_nuclear1126.jpg" width="100%"/><br/><sub><b>11-26</b> · Nuclear split: OKLO −83% vs CEG −38%</sub></td>
<td width="25%"><img src="assets/showcase/tt_cagr1125.jpg" width="100%"/><br/><sub><b>11-25</b> · MSFT vs NVDA: 27 years vs 6 years</sub></td>
<td width="25%"><img src="assets/showcase/tt_chatgpt1124.jpg" width="100%"/><br/><sub><b>11-24</b> · Same question, ChatGPT vs Bobby AI</sub></td>
</tr>
</table>

### AI 数字人 · Veo 3.1（Gemini）

人物、场景和声音都由 Veo 3.1 生成：agent 写好脚本，每句台词续写一段 7 秒，再叠数字卡。做法和每次被打回学到的规矩见 [`digital-human/`](digital-human/README.md)。

<table>
<tr>
<td width="25%"><a href="assets/digital-human/bankerdad1127.mp4"><img src="assets/digital-human/bankerdad1127.gif" width="100%"/></a><br/><sub><b>Banker Dad</b> · 11-27 · 和画外女儿对话 · <a href="assets/digital-human/bankerdad1127.mp4">带声音 MP4</a></sub></td>
<td width="25%"><a href="assets/digital-human/vince1119.mp4"><img src="assets/digital-human/vince1119.gif" width="100%"/></a><br/><sub><b>Vince</b> · 11-19 · 摄像头口播 + 数字卡 · <a href="assets/digital-human/vince1119.mp4">带声音 MP4</a></sub></td>
<td width="25%"><a href="assets/digital-human/walt1119.mp4"><img src="assets/digital-human/walt1119.gif" width="100%"/></a><br/><sub><b>Walt on Wall St</b> · 11-19 · 街头采访 · <a href="assets/digital-human/walt1119.mp4">带声音 MP4</a></sub></td>
<td width="25%"><a href="assets/digital-human/whatif1029.mp4"><img src="assets/digital-human/whatif1029.gif" width="100%"/></a><br/><sub><b>What If</b> · 10-29 · 回测主持 · <a href="assets/digital-human/whatif1029.mp4">带声音 MP4</a></sub></td>
</tr>
</table>

### 数据

<p align="center"><img src="assets/dashboard.png" alt="数据看板" width="100%"/></p>

<p align="center"><img src="assets/top6.jpg" alt="抖音播放 Top 6" width="100%"/></p>

同一个账号、同一条流水线，**选题线别拉开了八倍差距**：投教方法论线抖音播放中位 8,035，投研热点线 996。爆的全是"一个反直觉数字 + 历史规律"；小红书只认"值得存下来的一页笔记"。10 月起换成 3D 白衬板开场（12 支，中位 1,762）和实拍开场（6 支，中位 764），都没追上 9 月的米白手账（11 支，中位 11,949）。不过手账那批几乎全是投教题，这个差距更多是选题造成的，不全是画风。节奏体检回测过：剪得快慢解释不了播放，开场第一句才是主变量。

<details>
<summary><b>中文成片明细</b>（最新在前 · 封面 · 选题 · 皮肤 · 双平台数据 · 链接）。数据 = 创作者后台快照截至 2026-11-29；采集线 08-13 上线，更早的片没有数据；07 月头两支首帧空白，不列。完整字段见 <code>assets/videos.json</code></summary>

| 封面 | 日期 · 选题 | 皮肤 | 抖音 播放 · 赞 | 小红书 播放 · 藏 | |
|---|---|---|---|---|---|
| <img src="assets/covers/nvdagov1127.jpg" width="56"/> | 11-27 **美国托底英伟达？** | 实拍开场 | 910 · 13 | 3,272 · 5 | [抖音](https://www.douyin.com/video/7712799692333108518) [小红书](https://www.xiaohongshu.com/explore/6b095e90000000002b03f5eb) |
| <img src="assets/covers/dell1125.jpg" width="56"/> | 11-25 **电脑涨价，卖电脑的反而亏** | 实拍开场 | 116 · 1 | 138 · 0 | [抖音](https://www.douyin.com/video/7712047595945790746) [小红书](https://www.xiaohongshu.com/explore/6b06b297000000002b024099) |
| <img src="assets/covers/nflx1124.jpg" width="56"/> | 11-24 **Netflix 越涨价会员越多** | 实拍开场 | 617 · 4 | 296 · 2 | [抖音](https://www.douyin.com/video/7711612992202247451) [小红书](https://www.xiaohongshu.com/explore/6b052788000000002b0285fd) |
| <img src="assets/covers/bf1123.jpg" width="56"/> | 11-23 **黑五的钱进了谁的口袋** | 实拍开场 | 1,028 · 4 | 373 · 2 | [抖音](https://www.douyin.com/video/7711321876454280490) [小红书](https://www.xiaohongshu.com/explore/6b0416ed000000002b033a24) |
| <img src="assets/covers/thanks1119.jpg" width="56"/> | 11-19 **感恩节这周的美股** | 黑底 3D | 972 · 9 | 589 · 4 | [抖音](https://www.douyin.com/video/7709781990454676746) [小红书](https://www.xiaohongshu.com/explore/6afea5020000000018038bb3) |
| <img src="assets/covers/nvda1117.jpg" width="56"/> | 11-17 **黄仁勋离职后英伟达首份财报** | 实拍开场 | 0 · 0 | 7 · 0 | [抖音](https://www.douyin.com/video/7709055623081512232) [小红书](https://www.xiaohongshu.com/explore/6afc1259000000002903e230) |
| <img src="assets/covers/amat1112.jpg" width="56"/> | 11-12 **业绩好股价还跌？应用材料** | 深蓝数字卡 | 947 · 17 | 279 · 1 | [抖音](https://www.douyin.com/video/7707244161535053065) [小红书](https://www.xiaohongshu.com/explore/6af5a1bd000000001f01692d) |
| <img src="assets/covers/cpi1111.jpg" width="56"/> | 11-11 **CPI 超预期美股为何跌** | 实拍开场 | 1,261 · 12 | — · — | [抖音](https://www.douyin.com/video/7706854178546568502) |
| <img src="assets/covers/boj1110.jpg" width="56"/> | 11-10 **日本要加息，美股会跌吗** | 3D 白衬板 | 1,734 · 11 | 533 · 6 | [抖音](https://www.douyin.com/video/7706463670682930468) [小红书](https://www.xiaohongshu.com/explore/6af2dbec000000002903f706) |
| <img src="assets/covers/hedge1106.jpg" width="56"/> | 11-06 **AI 芯片跌掉 5 万亿，机构在干嘛** | 3D 白衬板 | 318 · 3 | 559 · 9 | [抖音](https://www.douyin.com/video/7704986933885144362) [小红书](https://www.xiaohongshu.com/explore/6aed9cd200000000240326b4) |
| <img src="assets/covers/midterm1105.jpg" width="56"/> | 11-05 **中期选举后哪些股票跌了** | 3D 白衬板 | 542 · 4 | 707 · 6 | [抖音](https://www.douyin.com/video/7704613749117717794) [小红书](https://www.xiaohongshu.com/explore/6aec49d40000000007003074) |
| <img src="assets/covers/nasdaq23h1104.jpg" width="56"/> | 11-04 **美股要开 23 小时** | 黑底 3D | 8,999 · 130 | 8,222 · 71 | [抖音](https://www.douyin.com/video/7704247914058583334) [小红书](https://www.xiaohongshu.com/explore/6aeafc890000000016005f41) |
| <img src="assets/covers/mrvl1103.jpg" width="56"/> | 11-04 **Marvell 溢价收购还大跌** | 3D 白衬板 | 4,790 · 42 | 338 · 1 | [抖音](https://www.douyin.com/video/7704136335879179554) [小红书](https://www.xiaohongshu.com/explore/6aea973f000000001100d778) |
| <img src="assets/covers/nasdaq1103.jpg" width="56"/> | 11-03 **财报不差，AI 股为何全跌** | 3D 白衬板 | 1,791 · 33 | 990 · 8 | [抖音](https://www.douyin.com/video/7703890842645318975) [小红书](https://www.xiaohongshu.com/explore/6ae9b7690000000015017d9e) |
| <img src="assets/covers/goog1029.jpg" width="56"/> | 10-30 **谷歌云翻倍股价反跌** | 3D 白衬板 | 215 · 2 | 292 · 1 | [抖音](https://www.douyin.com/video/7702414070493760804) [小红书](https://www.xiaohongshu.com/explore/6ae478d50000000025008367) |
| <img src="assets/covers/orcl1029.jpg" width="56"/> | 10-29 **甲骨文 300 亿现金流承诺** | 3D 白衬板 | 2,482 · 27 | — · — | [抖音](https://www.douyin.com/video/7702034698373008655) |
| <img src="assets/covers/antipo1029s.jpg" width="56"/> | 10-29 **Anthropic 招股书·精华版** | 3D 白衬板 | 622 · 7 | — · — | [抖音](https://www.douyin.com/video/7702034112474828074) |
| <img src="assets/covers/antipo1027.jpg" width="56"/> | 10-29 **Anthropic 招股书拆解** | 3D 白衬板 | 0 · 0 | — · — | [抖音](https://www.douyin.com/video/7701669947818200370) |
| <img src="assets/covers/msft1028.jpg" width="56"/> | 10-28 **微软财报前瞻** | 3D 白衬板 | 2,128 · 14 | — · — | [抖音](https://www.douyin.com/video/7701669429863615753) |
| <img src="assets/covers/nvdameta1027.jpg" width="56"/> | 10-28 **英伟达 30 亿入股 Meta** | 3D 白衬板 | 2,571 · 27 | — · — | [抖音](https://www.douyin.com/video/7701534428949974315) |
| <img src="assets/covers/memstock1026.jpg" width="56"/> | 10-27 **三星海力士 3 倍市盈率** | 3D 白衬板 | 1.6万 · 207 | — · — | [抖音](https://www.douyin.com/video/7701173666666581289) |
| <img src="assets/covers/tsla1019.jpg" width="56"/> | 10-19 **特斯拉Q3财报前瞻** | 实拍开场·横版 | 1,044 · 16 | — · — | [抖音](https://www.douyin.com/video/7698325889058114858) |
| <img src="assets/covers/be0924.jpg" width="56"/> | 09-24 **Bloom Energy 六周涨 70%** | 黑底点阵竖版 | 1,065 · 18 | — · — | [抖音](https://www.douyin.com/video/7689052096422874403) |
| <img src="assets/covers/oura0924.jpg" width="56"/> | 09-24 **Oura 上市：73% 是老股东在卖（投教）** | 俯拍拆解台 | 3,682 · 38 | — · — | [抖音](https://www.douyin.com/video/7689021966082198799) |
| <img src="assets/covers/witching0918.jpg" width="56"/> | 09-18 **美股四巫日（投教）** | 线索板·蓝图色 | 1,054 · 22 | — · — | [抖音](https://www.douyin.com/video/7687462341826383155) |
| <img src="assets/covers/midterm0917.jpg" width="56"/> | 09-17 **中期选举规律与美联储加息（投教）** | 侦探线索板 | 14.2万 · 2771 | — · — | [抖音](https://www.douyin.com/video/7686470616605576474) |
| <img src="assets/covers/predmkt0916.jpg" width="56"/> | 09-16 **预测市场加息定价（投教）** | 纪录片胶片 | 1.3万 · 94 | — · — | [抖音](https://www.douyin.com/video/7686101994079112457) |
| <img src="assets/covers/cpi0914.jpg" width="56"/> | 09-14 **CPI与议息：通胀新低却可能加息（投教）** | 纪录片胶片 | 1.9万 · 96 | — · — | [抖音](https://www.douyin.com/video/7685700536565304586) |
| <img src="assets/covers/spx0911.jpg" width="56"/> | 09-11 **进标普500是利好还是见光死（投教）** | 白板马克笔 | 619 · 20 | — · — | [抖音](https://www.douyin.com/video/7684234024776142090) |
| <img src="assets/covers/apple0910.jpg" width="56"/> | 09-10 **苹果发布会魔咒（投教）** | 米白手账 | 9,669 · 114 | 552 · 10 | [抖音](https://www.douyin.com/video/7683843609967299890) [小红书](https://www.xiaohongshu.com/explore/6aa27eef000000002901555a) |
| <img src="assets/covers/govstake0909.jpg" width="56"/> | 09-09 **美国政府持仓英特尔** | 米白手账 | 6.9万 · 771 | 174 · 1 | [抖音](https://www.douyin.com/video/7683465942864547081) [小红书](https://www.xiaohongshu.com/explore/6aa127900000000026038663) |
| <img src="assets/covers/soxbounce0908.jpg" width="56"/> | 09-08 **芯片股反弹三把尺子** | 米白手账 | 2.5万 · 331 | 900 · 13 | [抖音](https://www.douyin.com/video/7683122781717925171) [小红书](https://www.xiaohongshu.com/explore/6a9fefd90000000026009d4b) |
| <img src="assets/covers/anthipo0907.jpg" width="56"/> | 09-07 **Anthropic IPO深度（上）** | 米白手账 | 5,554 · 62 | 4,175 · 71 | [抖音](https://www.douyin.com/video/7682745430966308131) [小红书](https://www.xiaohongshu.com/explore/6a9e985c0000000028032ca1) |
| <img src="assets/covers/zaojia0904.jpg" width="56"/> | 09-04 **财报造假三信号（投教）** | 米白手账 | 1.2万 · 185 | 2,176 · 13 | [抖音](https://www.douyin.com/video/7681625528922672435) [小红书](https://www.xiaohongshu.com/explore/6a9a9ddc00000000280330eb) |
| <img src="assets/covers/rongduan0903.jpg" width="56"/> | 09-03 **美股熔断（投教）** | 米白手账 | 11.4万 · 1159 | 4,631 · 26 | [抖音](https://www.douyin.com/video/7681257457259220239) [小红书](https://www.xiaohongshu.com/explore/6a994f090000000026019084) |
| <img src="assets/covers/vix0902.jpg" width="56"/> | 09-02 **VIX恐慌指数（投教）** | 米白手账 | 6.1万 · 1018 | 4,925 · 61 | [抖音](https://www.douyin.com/video/7680902300176600326) [小红书](https://www.xiaohongshu.com/explore/6a980bfd000000002603386c) |
| <img src="assets/covers/druck07.jpg" width="56"/> | 09-01 **德鲁肯米勒30年不亏** | 米白手账 | 1.2万 · 223 | 2,256 · 84 | [抖音](https://www.douyin.com/video/7680531304831667483) [小红书](https://www.xiaohongshu.com/explore/6a96bab2000000002600b2f1) |
| <img src="assets/covers/earnwk0901.jpg" width="56"/> | 08-31 **本周财报前瞻（博通戴尔）** | 黑底点阵 | 7,981 · 60 | 1,226 · 7 | [抖音](https://www.douyin.com/video/7680171627069459763) [小红书](https://www.xiaohongshu.com/explore/6a95738a0000000005028031) |
| <img src="assets/covers/dividend0828.jpg" width="56"/> | 08-28 **美股股息与分红（投教）** | 米白手账 | 2,211 · 102 | 2.1万 · 233 | [抖音](https://www.douyin.com/video/7679027675154959625) [小红书](https://www.xiaohongshu.com/explore/6a91630b0000000020038017) |
| <img src="assets/covers/nvdahf0827.jpg" width="56"/> | 08-27 **英伟达买AI界GitHub** | 黑底点阵 | 5,788 · 48 | 497 · 2 | [抖音](https://www.douyin.com/video/7678664058974899498) [小红书](https://www.xiaohongshu.com/explore/6a90182e000000000502a6fe) |
| <img src="assets/covers/smartmoney0826.jpg" width="56"/> | 08-26 **美股港股聪明钱** | 米白手账 | 47.1万 · 12042 | 2.5万 · 758 | [抖音](https://www.douyin.com/video/7678293878365080847) [小红书](https://www.xiaohongshu.com/explore/6a8ec789000000000302a1be) |
| <img src="assets/covers/nvda0825.jpg" width="56"/> | 08-25 **英伟达Q2财报前瞻** | 黑底点阵·CRT | 1,275 · 22 | 5,627 · 27 | [抖音](https://www.douyin.com/video/7677930562912357673) [小红书](https://www.xiaohongshu.com/explore/6a8d7d99000000002503b1c7) |
| <img src="assets/covers/caibao101.jpg" width="56"/> | 08-24 **财报如何影响股价（投教）** | 米白手账 | 8,755 · 118 | 1,294 · 30 | [抖音](https://www.douyin.com/video/7677543772825144576) [小红书](https://www.xiaohongshu.com/explore/6a8c1cac000000002a02c4bd) |
| <img src="assets/covers/mrna0820.jpg" width="56"/> | 08-20 **莫德纳单日涨177%** | 黑底点阵 | 437 · 7 | 4,396 · 34 | [抖音](https://www.douyin.com/video/7676066166518975786) [小红书](https://www.xiaohongshu.com/explore/6a86dda200000000330084c7) |
| <img src="assets/covers/yushu0819.jpg" width="56"/> | 08-19 **宇树上市首日暴涨** | 黑底点阵 | 311 · 7 | 2,472 · 12 | [抖音](https://www.douyin.com/video/7675696957876129034) [小红书](https://www.xiaohongshu.com/explore/6a858d990000000025012ba8) |
| <img src="assets/covers/baba0818.jpg" width="56"/> | 08-18 **阿里财报前瞻** | 黑底点阵 | 268 · 4 | 1,533 · 22 | [抖音](https://www.douyin.com/video/7675343912336248099) [小红书](https://www.xiaohongshu.com/explore/6a844cad000000002202e9e2) |
| <img src="assets/covers/anthipo0817.jpg" width="56"/> | 08-17 **Anthropic十月IPO** | 黑底点阵 | 136 · 1 | 6,750 · 86 | [抖音](https://www.douyin.com/video/7674955970715454766) [小红书](https://www.xiaohongshu.com/explore/6a82ebcc000000002202f80f) |
| <img src="assets/covers/sndk0814.jpg" width="56"/> | 08-14 **闪迪投资者日** | 黑底点阵 | 111 · 1 | 1,898 · 20 | [抖音](https://www.douyin.com/video/7673830436547693862) [小红书](https://www.xiaohongshu.com/explore/6a7eec1a0000000028031b2e) |
| <img src="assets/covers/burry0813.jpg" width="56"/> | 08-13 **大空头加仓做空Nebius** | 黑底点阵·CRT | 155 · 2 | 1.4万 · 144 | [抖音](https://www.douyin.com/video/7673484810978954496) [小红书](https://www.xiaohongshu.com/explore/6a7db1c5000000003400d9c8) |
| <img src="assets/covers/indexetf.jpg" width="56"/> | 08-12 **股票指数和ETF** | 贴纸动画 | 63 · 1 | 1,942 · 20 | [抖音](https://www.douyin.com/video/7673106294231895348) [小红书](https://www.xiaohongshu.com/explore/6a7c593e000000003300f9fb) |
| <img src="assets/covers/nvda0811.jpg" width="56"/> | 08-11 **英伟达5000亿循环融资** | 黑底点阵·实拍开场 | 1,975 · 29 | 7,084 · 50 | [抖音](https://www.douyin.com/video/7672722362931989810) [小红书](https://www.xiaohongshu.com/explore/6a7afc580000000035015712) |
| <img src="assets/covers/brk0810.jpg" width="56"/> | 08-10 **伯克希尔Q2财报** | 黑底点阵 | 112 · 3 | 1,688 · 7 | [抖音](https://www.douyin.com/video/7672371533318212890) [小红书](https://www.xiaohongshu.com/explore/6a79bd50000000002500f610) |
| <img src="assets/covers/sixops.jpg" width="56"/> | 08-07 **6个金融股票基础操作** | 贴纸动画 | 8,035 · 262 | 3,768 · 70 | [抖音](https://www.douyin.com/video/7671193282898103595) [小红书](https://www.xiaohongshu.com/explore/6a758db6000000002202cf32) |
| <img src="assets/covers/shop0806.jpg" width="56"/> | 08-06 **Shopify财报快评** | 黑底点阵 | 151 · 1 | 1,567 · 6 | [抖音](https://www.douyin.com/video/7670896138253389083) [小红书](https://www.xiaohongshu.com/explore/6a747f2b000000003300f209) |
| <img src="assets/covers/aapl0805.jpg" width="56"/> | 08-05 **苹果告OpenAI·45年股价史** | 黑底点阵 | 141 · 1 | 2,073 · 5 | [抖音](https://www.douyin.com/video/7670552013830229286) [小红书](https://www.xiaohongshu.com/explore/6a73466c000000003400db20) |
| <img src="assets/covers/pltr0805.jpg" width="56"/> | 08-05 **Palantir财报暴涨30%** | 黑底点阵 | 131 · 2 | 2,799 · 15 | [抖音](https://www.douyin.com/video/7670511459692072233) [小红书](https://www.xiaohongshu.com/explore/6a7321a5000000003400d780) |
| <img src="assets/covers/spacexq2.jpg" width="56"/> | 08-04 **SpaceX上市后首份财报** | 紫底涟漪 | 162 · 5 | 3,884 · 21 | [抖音](https://www.douyin.com/video/7670122038241037578) [小红书](https://www.xiaohongshu.com/explore/6a71bf66000000003301e180) |
| <img src="assets/covers/leopold0731.jpg" width="56"/> | 07-31 **Leopold 450亿爆仓** | 黑底+实拍开场 | — · — | — · — | [抖音](https://www.douyin.com/video/7668642469067754790) [小红书](https://www.xiaohongshu.com/explore/6a6c7cc20000000025017e8d) |
| <img src="assets/covers/inflation.jpg" width="56"/> | 07-30 **通货膨胀是什么** | 贴纸动画 | — · — | — · — | [抖音](https://www.douyin.com/video/7668270799157071139) [小红书](https://www.xiaohongshu.com/explore/6a6b2a7a000000002800630a) |
| <img src="assets/covers/skhynix0729.jpg" width="56"/> | 07-29 **海力士史上最赚钱季度** | 紫底涟漪 | — · — | — · — | [抖音](https://www.douyin.com/video/7667836835464285486) [小红书](https://www.xiaohongshu.com/explore/6a69a0f8000000001d02285d) |
| <img src="assets/covers/hynix0728.jpg" width="56"/> | 07-28 **韩股暴跌·海力士财报** | 紫底涟漪 | — · — | — · — | [抖音](https://www.douyin.com/video/7667555575688858922) [小红书](https://www.xiaohongshu.com/explore/6a68a11c000000000c0171ee) |
| <img src="assets/covers/bigfour0727.jpg" width="56"/> | 07-27 **四巨头财报周前瞻** | 紫底涟漪 | — · — | — · — | [抖音](https://www.douyin.com/video/7667170894598507827) [小红书](https://www.xiaohongshu.com/explore/6a6742d9000000001c012dc1) |
| <img src="assets/covers/shortsell.jpg" width="56"/> | 07-24 **什么是做空** | 贴纸动画 | — · — | — · — | [抖音](https://www.douyin.com/video/7666042017121602859) [小红书](https://www.xiaohongshu.com/explore/6a6340710000000010027796) |
| <img src="assets/covers/googleq2earn.jpg" width="56"/> | 07-23 **谷歌Q2财报分析** | 紫底涟漪 | — · — | — · — | [抖音](https://www.douyin.com/video/7665677683182898484) [小红书](https://www.xiaohongshu.com/explore/6a61ecf2000000001b01db20) |

</details>

<br/>

## 横屏知识短片（无口播）

<table><tr>
<td><img src="assets/kfilm/37%25法则_封面_1920x1080.jpg" width="100%"/><br/><sub><b>《37% 法则》</b> 看多少家公司，才该下手（最优停止，Flood 1949 → Chow 等 1964）</sub></td>
<td><img src="assets/kfilm/幸存者偏差_封面_1920x1080.jpg" width="100%"/><br/><sub><b>《幸存者偏差》</b> 榜单上的基金，都是飞回来的飞机（Wald 1943 · SPIVA 2024：20 年只有 33% 存活）</sub></td>
<td><img src="assets/kfilm/利率的形状_封面_1920x1080.jpg" width="100%"/><br/><sub><b>《利率的形状》</b> 1694 → 2026 九个节点（英格兰银行 8% → 沃尔克 20% → 零利率 → 3.75–4%）</sub></td>
</tr></table>

<p align="center"><img src="assets/demo_kfilm.gif" alt="知识短片" width="70%"/></p>

对标 #vibe知识大赏 头部格式做的产品线：横屏 2–3 分钟、无口播、一行字幕即脚本、年份 HUD + 文献角标 + 片尾文献卡。`kfilm/` 引擎把一份 storyboard（约 60 行字幕 + 15 个场景对象，不写场景代码）同时渲成 1920×1080 和 1080×1920；皮肤 `museum`。三支样片的 storyboard 在 `kfilm/films/`，赛道调研结论在 `agent/expand.md` §F。

<p align="center"><img src="assets/kfilm/survivor_sheet.jpg" alt="幸存者偏差 联系表" width="100%"/></p>

<br/>

## 3D 拆解片

10 月底开始，中文投研片一律用 3D 英雄镜头开场，然后**一镜到底穿过真实的 3D 道具**讲完整条。起因是我嫌 2D 卡片的动效太简单。

<table>
<tr>
<td width="33%"><img src="assets/3d/memstock1026.gif" width="100%"/><br/><sub><b>三星海力士 3 倍市盈率</b> · 芯片堆成大楼，镜头推进</sub></td>
<td width="33%"><img src="assets/3d/antipo1027.gif" width="100%"/><br/><sub><b>Anthropic 招股书</b> · 招股书做成一本书，封面就是“亏损 = 收入×5”</sub></td>
<td width="33%"><img src="assets/3d/nasdaq1103.gif" width="100%"/><br/><sub><b>纳指跌一成</b> · AI 积木越堆越高，压翻跷跷板</sub></td>
</tr>
</table>

<table>
<tr>
<td width="16%"><img src="assets/3d/boj1110.jpg" width="100%"/><br/><sub>11-10 · 日本加息</sub></td>
<td width="16%"><img src="assets/3d/hedge1106.jpg" width="100%"/><br/><sub>11-06 · 机构怎么避险</sub></td>
<td width="16%"><img src="assets/3d/midterm1105.jpg" width="100%"/><br/><sub>11-05 · 选举后谁跌了</sub></td>
<td width="16%"><img src="assets/3d/mrvl1103.jpg" width="100%"/><br/><sub>11-03 · Marvell 收购</sub></td>
<td width="16%"><img src="assets/3d/orcl1029.jpg" width="100%"/><br/><sub>10-29 · 甲骨文 300 亿承诺</sub></td>
<td width="16%"><img src="assets/3d/msft1028.jpg" width="100%"/><br/><sub>10-28 · 微软财报前瞻</sub></td>
</tr>
</table>

做法（代码 [`motionkit/three/kit3d.jsx`](motionkit/three/kit3d.jsx)，规范见 [`agent/pipelines/motion/three-motion.md`](agent/pipelines/motion/three-motion.md#5-一镜到底-3d-拆解片2026-10-28-起)）：

- **第 0 帧就是英雄镜头，也是封面**：3D 主体 + 立体硬数字 + 公司 logo，第一帧就完整，第 1 帧才开始动。
- **全片一台相机**（`camFromKeys`）：每段选匀速 / 缓入缓出 / 甩镜头；甩镜头只占这一段最后 12 帧，免得扫过空桌面，模糊量跟着镜头速度走。
- **确定性渲染**：所有东西只跟帧号有关，不用 `useFrame`、时钟和无种子随机数，每次渲出来一模一样。
- **2D 标注跟着 3D 物体走**（`project()`）。3D 里的中文只用粗体子集字体里的字（数字、亿、万、%、$），其余文字都走 2D 标注。
- **贴图在画布外预加载**，画布挂上后再等两帧才截图；少一步第 0 帧就是空的。
- 白色影棚质感：透明画布、阴影接收面、环境反射。震屏只留给真正的转折点，官号后来干脆去掉了。

10-27 到 11-10 白底版一共发了 12 条，抖音播放中位 1,762，最高 1.6 万（三星海力士）。

<br/>

## 它怎么工作

<p align="center"><img src="assets/pipeline.svg" alt="pipeline" width="100%"/></p>

- **决策引擎**（`agent/decide.md`）：先给内容打 8 个标签（意图 / 时效 / 抽象度 / 数据形态 / 主角 / 素材 / 情绪 / 平台），再定 **格式**（20 种）× **皮肤**（按台账避开最近用过的）× **主技术**（实拍 / 数据可视化 / MG / 3D / 贴纸 / 录屏 / AI 生成）；每句口播标一个**画面功能**（认人 · 砸数 · 看变化 · 比大小 · 讲机制 · 追流向 · 转折 …）再选手法，转场必须写明"带过去的元素"。
- **第 4 步是硬闸门**：文字分镜表没点头，不写一行代码。
- **QC 三件**：`pace_check`（视觉节奏）· `cover_diff`（首帧查重，回测抓出了被限流那一对：相似度 1.000）· 审片卡（干净上下文的 subagent 打分，不自评）。发布后 `retention_curve` 把完播曲线拆成开场漏 / 断崖 / 匀速三类回写规则。

<br/>

## 8 套视觉皮肤

<p align="center"><img src="assets/skins_7.jpg" alt="7 skins" width="100%"/></p>

同一份分镜换一行 `import` 就是另一套片子。每套 `skins/<id>/kit.jsx` 实现同一组导出（`Backdrop · Enter · Headline · Hero · Label · Delta · Mark · Stamp · Panel · Photo · DateMark · ChapterMark · Wipe · Disclaimer`），`skins/_showcase` 用同一份三拍分镜渲每套样张。

<p align="center"><img src="assets/skins_overview.jpg" alt="同一分镜 × 4 套皮肤" width="100%"/></p>

<br/>

## 组件库 motionkit

<p align="center"><img src="assets/3d_mg_overview.jpg" alt="3D / MG" width="100%"/></p>
<p align="center"><sub>上：立体数字 · 硬币 · 等距数据城市 · 粒子聚合 · 3D 卡片 ｜ 下：图形变形 + 放射线 · 环形占比 · 流动线 · 逐词动态字 · 液态揭示</sub></p>

<p align="center"><img src="assets/ui_motion_overview.jpg" alt="幕间 / 界面道具 / 小伙伴" width="100%"/></p>
<p align="center"><sub>上：logo 轨道环 → 对话气泡 + 光标点开关 + 选框 → 上一场缩成卡片 + 按幕换底 → 贴纸大字 + 常驻小伙伴 ｜ 下：界面动效皮肤三拍</sub></p>

| | |
|---|---|
| 镜头 · 切点 · 幕间 | `Camera / Punch / Parallax` · `Shot`（cut-the-curve / zoom / pull）· `LeakAt` 光漏 · `ColorFlood` 按幕换底 · `Carry` 共享元素 · `NestZoom` 缩成卡片 |
| MG · 金融 · 界面 | `Morph · Burst · Ring · FlowLine · KineticWords · LiquidReveal · Lottie` · `Candles` K 线 · `SplitFlap` 翻牌 · `Cursor · SelectionBox · Toggle · ChatBubble · StickerPill · OrbitRing` · `BobbyBuddy` |
| 3D · 音效 · 字体 | `Number3D · Coin3D · IsoCity3D · Particles3D · Card3D · Bars3D · Globe3D`（`--gl=angle`）· `SfxTrack` + 7 种程序合成音效 · `type.js` 19 款字体 / 8 组配对 / 投放安全组 |

<p align="center"><img src="assets/type_specimen.jpg" alt="字体样张" width="56%"/></p>

<br/>

## 使用

```bash
git clone https://github.com/wcy4213/voiceover-motion-video.git video-agent && cd video-agent
ln -s "$(pwd)/agent" agent        # skill 入口 agent/SKILL.md
pip install funasr soundfile librosa numpy pillow && brew install ffmpeg
pnpm add remotion@4.0.438 @remotion/{cli,noise,paths,shapes,transitions,motion-blur,three,light-leaks,captions,lottie}@4.0.438 three@0.185 @react-three/fiber@9 @react-three/drei@10 three-globe lottie-web
bash public/fonts/fetch_fonts.sh                            # 补下载未随仓库分发的字体
```

然后在 Claude Code 里说一句「做一条「美联储降息 25bp 美股反跌」的抖音 75 秒视频」，agent 先回**制作单 + 文字分镜表**，你点头后才搭工程。

```
agent/        SKILL.md 入口 · decide 决策引擎 · craft/（20 格式 · 留存 · 美术 · 皮肤台账 · 字体许可）· pipelines/ · script/ · scripts/
motionkit/    组件库 + demo        skins/   7 套皮肤 + _showcase        public/   OFL 字体 · 音效 · 示例 logo
template/     独立最小 Remotion 工程        assets/   配图 · 封面 · videos.json
digital-human/ Veo 3.1 种子镜头 · 续写链 · 样片评测 · 同一房间混音
```

<br/>

## 迭代

| | | |
|---|---|---|
| **v5** | 2026-10-09 | 6 个 skill 合并成一个 agent；决策引擎、23 格式、留存与美术手册；7 套契约皮肤、字体系统（逐款许可核验）；3D / MG / 音效 / 幕间 / 界面道具；节奏体检 · 封面查重 · 完播诊断 · 节拍网格；`kfilm` 知识短片引擎 + 三支样片；接入 remotion-dev/skills 等 GitHub 技能；抖音两轮调研（585 + 245 条） |
| v4 | 09-02 | 黑底点阵 / 分析师手账两套皮肤、motionkit、烧录字幕、排版自动质检、实拍开场模板 |
| v3 | 07-24 | 首帧防同质化规范（被限流后）、B-roll 素材管线与版权红线 |
| v2 | 07-22 | 转场分层级、字幕安全区、文字上限、过冲上限、高管出场组件 |
| v1 | 07-21 | 转写 → 分镜 → 确认 → Remotion → 抽帧 → 渲染，首支成片 |

<br/>

<sub>**许可**：代码与文档 MIT。仓库只随附 SIL OFL 字体，其余从官方下载（`public/fonts/README.md`，逐款结论见 `agent/craft/fonts-license.md`）；音效为程序合成；Remotion 对营利组织有 Company License 要求，请自行确认。内部逐条规则清单、脚本语料、第三方参考原文未随仓库分发。<br/>
**Credits**：由 [Claude Code](https://claude.com/claude-code) 全程构建 · [FunASR / SenseVoice](https://github.com/modelscope/FunASR) · [Remotion](https://remotion.dev) · [three.js](https://threejs.org) · [librosa](https://librosa.org) · 动效法则参考 [remotion-dev/skills](https://github.com/remotion-dev/skills) · [hyperframes](https://github.com/heygen-com/hyperframes) · [motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) · [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) · [LottieFiles motion-design-skill](https://github.com/LottieFiles/motion-design-skill) · [vibe-motion/skills](https://github.com/vibe-motion/skills)</sub>
