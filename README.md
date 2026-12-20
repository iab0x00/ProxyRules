# ProxyRules

Personal split-routing rules, ad-blocking rewrites and scripts for Surge / Shadowrocket / Quantumult X / sing-box.

## Layout

```
ProxyRules/
├── Rule/           # Text rule sets (.txt)
├── Sing/           # sing-box rule sets (.json source + .srs binary)
├── Rewrite/        # Rewrite / ad-blocking modules (.sgmodule / .snippet / .srmodule)
├── Script/         # Scripts
├── Resource/       # Resource files
└── Mock/           # Mock files
```

## Disclaimer

- Resources in this repository are for personal learning, research and experimentation only. Commercial or profit-making use is strictly prohibited.
- Redistribution, sharing or publishing to mainland platforms (social media, blogs, forums, code hosting, etc.) in any form is prohibited.
- Third-party content remains the property of its original authors.
- Everything is provided as-is, at your own risk. The maintainer is not liable for any direct or indirect loss.

## Quick Start

- Before using rewrites / modules, make sure the certificate is generated, installed and trusted.
- Quantumult X requires a resource parser when adding rules.
- For Shadowrocket, system proxy mode is recommended; avoid updating the app too frequently when using ad-removal modules.

## Rule Sets

Select the `RULE-SET` / `DOMAIN-SET` type as appropriate when adding.

| Rule | Description | Text | sing-box JSON | sing-box SRS |
| :--- | :--- | :--- | :--- | :--- |
| AI | Aggregated AI services (OpenAI / Claude / Gemini, etc.) | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/AI.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/AI.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/AI.srs) |
| AINA | Aggregated AI services, excluding Apple | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/AINA.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/AINA.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/AINA.srs) |
| Apple | Apple services | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Apple.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Apple.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Apple.srs) |
| AppleIntelligence | Apple Intelligence | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/AppleIntelligence.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/AppleIntelligence.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/AppleIntelligence.srs) |
| BiliCN | Bilibili (mainland domains) | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/BiliCN.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/BiliCN.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/BiliCN.srs) |
| Block | Lightweight ad blocking | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Block.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Block.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Block.srs) |
| Crypto | Cryptocurrency exchanges | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Crypto.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Crypto.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Crypto.srs) |
| DeepSeek | DeepSeek | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/DeepSeek.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/DeepSeek.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/DeepSeek.srs) |
| Direct | Direct connection | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Direct.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Direct.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Direct.srs) |
| Google | Google services | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Google.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Google.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Google.srs) |
| IPCheck | IP lookup sites | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/IPCheck.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/IPCheck.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/IPCheck.srs) |
| LAN | Local network | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/LAN.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/LAN.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/LAN.srs) |
| Line | LINE | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Line.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Line.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Line.srs) |
| Microsoft | Microsoft services | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Microsoft.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Microsoft.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Microsoft.srs) |
| Netflix | Netflix | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Netflix.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Netflix.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Netflix.srs) |
| OneDrive | OneDrive | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/OneDrive.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/OneDrive.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/OneDrive.srs) |
| PayPal | PayPal | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/PayPal.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/PayPal.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/PayPal.srs) |
| Proxy | Common proxy rules | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Proxy.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Proxy.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Proxy.srs) |
| Spotify | Spotify | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Spotify.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Spotify.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Spotify.srs) |
| Talkatone | Talkatone | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Talkatone.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Talkatone.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Talkatone.srs) |
| Teams | Microsoft Teams | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Teams.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Teams.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Teams.srs) |
| Telegram | Telegram | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Telegram.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Telegram.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/Telegram.srs) |
| X | X (Twitter) | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/X.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/X.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/X.srs) |
| YouTube | YouTube | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/YouTube.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/YouTube.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/YouTube.srs) |
| cn_domain | Mainland China domains | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/cn_domain.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/cn_domain.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/cn_domain.srs) |
| cn_ip | Mainland China IPs | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/cn_ip.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/cn_ip.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/cn_ip.srs) |
| cn_ip_nr | Mainland China IPs (no-resolve) | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/cn_ip_nr.txt) | — | — |
| tld-not-cn | Non-mainland TLDs | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/tld-not-cn.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/tld-not-cn.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Sing/tld-not-cn.srs) |

> The sing-box versions under `Sing/` are generated automatically from `Rule/` by CI; do not edit them by hand. Rule types with no sing-box equivalent (`USER-AGENT`, `IP-ASN`) are dropped during conversion.

## Rewrite Modules

| Module | Description | Shadowrocket | Quantumult X |
| :--- | :--- | :--- | :--- |
| YouTubeNoAd | YouTube ad removal | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/YouTubeNoAd.sgmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/YouTubeNoAd.snippet) |
| BiliIntlClean | Bilibili international cleanup (removes trending / search discovery) | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/BiliIntlClean.sgmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/BiliIntlClean.snippet) |
| WeiboIntl | Weibo Lite ad removal | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/WeiboIntl.sgmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/WeiboIntl.snippet) |
| DiDiClean | DiDi ad removal | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/DiDiClean.sgmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/DiDiClean.snippet) |
| RedBook | Xiaohongshu ad / watermark removal | [.srmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/RedBook.srmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/RedBook.snippet) |
| NodeSeek | NodeSeek cookie capture + daily check-in | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/NodeSeek.sgmodule) | [.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Script/NodeSeek.js) |
| RedBook | Xiaohongshu ad / watermark removal | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/RedBook.sgmodule) | — |
| NetInfo | Entry / exit IP info notification on network change (ported from xream) | [.srmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/NetInfo.srmodule) | — |
| Plugin2Rocket | Plugin conversion (Shadowrocket) | [.srmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/Plugin2Rocket.srmodule) | — |
| PluginHub2Rocket | Kelee plugin hub conversion (Shadowrocket) | [.srmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/PluginHub2Rocket.srmodule) | — |
| PluginHub2QX | Kelee plugin hub conversion (Quantumult X, resource parser required) | — | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rewrite/PluginHub2QX.snippet) |

## Scripts & Resources

| File | Description |
| --- | --- |
| [Script/NodeSeek.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Script/NodeSeek.js) | NodeSeek cookie capture + daily check-in (used with the NodeSeek module) |
| [Script/rednote.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Script/rednote.js) | Xiaohongshu ad / watermark removal (used with the RedBook module, from RuCu6) |
| [Script/youtube.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Script/youtube.js) | YouTube script |
| [Script/gpt-app.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Script/gpt-app.js) / [Script/gpt-web.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Script/gpt-web.js) | ChatGPT app / web scripts |
| [Script/netflix.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Script/netflix.js) | Netflix script |
| [Script/ippure.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Script/ippure.js) | IP purity check script |
| [Mock/reject-dict.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Mock/reject-dict.json) | Mock empty response |

## IP Info Lookup

Check the location, organization, attributes (broadcast / native) and risk score of your current IP, for reference only.

- Add the [shortcut](https://www.icloud.com/shortcuts/6ae49d67efef4eb898185d3b4cc8cf13) and see the notes inside it for usage.

![Example result](https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Resource/ippuretest.png)
