# ProxyRules

自用 Surge / Shadowrocket / Quantumult X / sing-box 的分流规则、去广告重写与脚本等。

## 目录结构

```
ProxyRules/
├── Rule/           # 通用分流规则（.txt）
├── Sing/           # sing-box 规则（.json 源格式 + .srs 编译格式）
├── Rewrite/        # 重写 / 去广告模块（.sgmodule / .snippet / .srmodule）
├── Script/         # 脚本（.js）
├── Resource/       # 资源文件
└── Mock/           # Mock 文件
```

## 免责声明

- 本仓库资源仅供个人学习、研究与实验使用，严禁用于任何商业或盈利目的。
- 禁止以任何形式转载、分享或发布至国内平台（含社交媒体、博客、论坛、代码托管平台等）。
- 所有资源仅供参考，使用者自行承担风险，维护者不对任何直接或间接损失承担责任。

## 快速开始

- 使用重写 / 模块前请确认已完成证书生成、安装与信任。
- 添加规则时，规则类型选择 `RULE-SET`；Quantumult X 需启用资源解析器。
- Shadowrocket 推荐使用 HTTP 代理模式；去广告模块不建议频繁更新 App。

## 文本规则集

| 规则 | 适用场景 | 链接 |
| :--- | :--- | :--- |
| AI | OpenAI / Claude / Gemini 等聚合 AI | [Rule/AI.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/AI.txt) |
| AINA | 聚合 AI（不含 Apple） | [Rule/AINA.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/AINA.txt) |
| Apple | Apple 服务 | [Rule/Apple.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Apple.txt) |
| AppleIntelligence | Apple AI | [Rule/AppleIntelligence.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/AppleIntelligence.txt) |
| BiliCN | 哔哩哔哩国内域名 | [Rule/BiliCN.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/BiliCN.txt) |
| Block | 轻量去广告 | [Rule/Block.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Block.txt) |
| Crypto | 加密货币交易所 | [Rule/Crypto.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Crypto.txt) |
| DeepSeek | DeepSeek | [Rule/DeepSeek.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/DeepSeek.txt) |
| Direct | 直连 | [Rule/Direct.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Direct.txt) |
| Google | Google 服务 | [Rule/Google.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Google.txt) |
| IPCheck | IP 查询网站 | [Rule/IPCheck.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/IPCheck.txt) |
| LAN | 局域网直连 | [Rule/LAN.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/LAN.txt) |
| Line | LINE | [Rule/Line.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Line.txt) |
| Microsoft | 微软服务 | [Rule/Microsoft.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Microsoft.txt) |
| Netflix | Netflix | [Rule/Netflix.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Netflix.txt) |
| OneDrive | OneDrive | [Rule/OneDrive.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/OneDrive.txt) |
| PayPal | PayPal | [Rule/PayPal.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/PayPal.txt) |
| Proxy | 常用代理 | [Rule/Proxy.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Proxy.txt) |
| Spotify | Spotify | [Rule/Spotify.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Spotify.txt) |
| Talkatone | Talkatone | [Rule/Talkatone.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Talkatone.txt) |
| Teams | Teams 分流 | [Rule/Teams.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Teams.txt) |
| Telegram | Telegram | [Rule/Telegram.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Telegram.txt) |
| X | X (Twitter) | [Rule/X.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/X.txt) |
| YouTube | YouTube | [Rule/YouTube.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/YouTube.txt) |
| cn_domain | 国内域名直连 | [Rule/cn_domain.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/cn_domain.txt) |
| cn_ip | 国内 IP 直连 | [Rule/cn_ip.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/cn_ip.txt) |
| cn_ip_nr | 国内 IP 直连（no-resolve 版） | [Rule/cn_ip_nr.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/cn_ip_nr.txt) |
| tld-not-cn | 非中国顶级域名后缀表（非标准规则格式） | [Rule/tld-not-cn.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/tld-not-cn.txt) |
| Google+ | Google IP（GEOIP，需 Loyalsoldier geoip 库） | [Rule/Google+.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Google%2B.txt) |

## sing-box 规则

`Sing/` 提供同规则集的 sing-box 版本：`.json` 为源格式（可直接 `rule_set` 引用），`.srs` 为编译格式（本地/远程加载）。

| 规则 | JSON | SRS |
| :--- | :--- | :--- |
| AI | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/AI.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/AI.srs) |
| AINA | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/AINA.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/AINA.srs) |
| Apple | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Apple.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Apple.srs) |
| AppleIntelligence | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/AppleIntelligence.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/AppleIntelligence.srs) |
| BiliCN | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/BiliCN.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/BiliCN.srs) |
| Block | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Block.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Block.srs) |
| Crypto | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Crypto.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Crypto.srs) |
| DeepSeek | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/DeepSeek.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/DeepSeek.srs) |
| Direct | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Direct.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Direct.srs) |
| Google | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Google.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Google.srs) |
| IPCheck | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/IPCheck.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/IPCheck.srs) |
| LAN | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/LAN.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/LAN.srs) |
| Line | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Line.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Line.srs) |
| Microsoft | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Microsoft.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Microsoft.srs) |
| Netflix | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Netflix.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Netflix.srs) |
| OneDrive | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/OneDrive.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/OneDrive.srs) |
| PayPal | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/PayPal.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/PayPal.srs) |
| Proxy | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Proxy.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Proxy.srs) |
| Spotify | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Spotify.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Spotify.srs) |
| Talkatone | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Talkatone.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Talkatone.srs) |
| Teams | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Teams.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Teams.srs) |
| Telegram | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Telegram.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Telegram.srs) |
| X | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/X.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/X.srs) |
| YouTube | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/YouTube.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/YouTube.srs) |
| cn_domain | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/cn_domain.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/cn_domain.srs) |
| cn_ip | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/cn_ip.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/cn_ip.srs) |
| tld-not-cn | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/tld-not-cn.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/tld-not-cn.srs) |

## 重写模块

| 模块 | 适用场景 | 小火箭 | QX |
| :--- | :--- | :--- | :--- |
| YouTubeNoAd | YouTube 去广告 | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/YouTubeNoAd.sgmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/YouTubeNoAd.snippet) |
| BiliIntlClean | 国际版哔哩净化（移除热搜、搜索发现） | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/BiliIntlClean.sgmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/BiliIntlClean.snippet) |
| WeiboIntl | 微博轻享版去广告 | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/WeiboIntl.sgmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/WeiboIntl.snippet) |
| DiDiClean | 滴滴出行去广告 | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/DiDiClean.sgmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/DiDiClean.snippet) |
| RedBook | 小红书去广告及水印 | [.srmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/RedBook.srmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/RedBook.snippet) |
| NodeSeek | NodeSeek Cookie 捕获 + 每日签到 | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/NodeSeek.sgmodule) | [.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/NodeSeek.js) |
| RedBook (Surge) | 小红书去广告及水印 | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/RedBook.sgmodule) | - |
| NetInfo | 网络变化时入口/落地信息查询通知（移植自 xream） | [.srmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/NetInfo.srmodule) | - |
| Plugin2Rocket | 插件转换（小火箭） | [.srmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/Plugin2Rocket.srmodule) | - |
| PluginHub2Rocket | 可莉插件中心转换（小火箭） | [.srmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/PluginHub2Rocket.srmodule) | - |
| PluginHub2QX | 可莉插件中心转换（QX，需资源解析器） | - | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/PluginHub2QX.snippet) |

## 脚本与资源

| 文件 | 说明 |
| --- | --- |
| [Script/NodeSeek.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/NodeSeek.js) | NodeSeek Cookie 捕获 + 每日签到（配合 NodeSeek 模块） |
| [Script/rednote.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/rednote.js) | 小红书去广告/去水印（配合 RedBook 模块，转自 RuCu6） |
| [Script/youtube.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/youtube.js) | YouTube 相关脚本 |
| [Script/gpt-app.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/gpt-app.js) / [Script/gpt-web.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/gpt-web.js) | ChatGPT App / Web 相关脚本 |
| [Script/netflix.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/netflix.js) | Netflix 相关脚本 |
| [Script/ippure.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/ippure.js) | IP 纯净度查询脚本 |
| [Resource/MTProto-DC-Config.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Resource/MTProto-DC-Config.json) | Telegram MTProto DC 配置 |
| [Mock/reject-dict.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Mock/reject-dict.json) | Mock 空响应 |

## IP 信息查询

快速查询当前 IP 的定位、组织、属性（广播/原生）与风险评分，仅供参考。

- 使用方法：添加 [快捷指令](https://www.icloud.com/shortcuts/6ae49d67efef4eb898185d3b4cc8cf13)，说明参考快捷指令内部注释。

![查询结果示例](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Resource/ippuretest.png)
