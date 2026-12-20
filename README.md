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
| AI | Aggregated AI services (OpenAI / Claude / Gemini, etc.) | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/AI.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/AI.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/AI.srs) |
| AINA | Aggregated AI services, excluding Apple | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/AINA.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/AINA.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/AINA.srs) |
| Apple | Apple services | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Apple.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Apple.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Apple.srs) |
| AppleIntelligence | Apple Intelligence | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/AppleIntelligence.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/AppleIntelligence.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/AppleIntelligence.srs) |
| BiliCN | Bilibili (mainland domains) | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/BiliCN.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/BiliCN.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/BiliCN.srs) |
| Block | Lightweight ad blocking | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Block.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Block.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Block.srs) |
| Crypto | Cryptocurrency exchanges | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Crypto.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Crypto.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Crypto.srs) |
| DeepSeek | DeepSeek | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/DeepSeek.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/DeepSeek.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/DeepSeek.srs) |
| Direct | Direct connection | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Direct.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Direct.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Direct.srs) |
| Google | Google services | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Google.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Google.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Google.srs) |
| IPCheck | IP lookup sites | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/IPCheck.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/IPCheck.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/IPCheck.srs) |
| LAN | Local network | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/LAN.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/LAN.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/LAN.srs) |
| Line | LINE | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Line.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Line.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Line.srs) |
| Microsoft | Microsoft services | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Microsoft.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Microsoft.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Microsoft.srs) |
| Netflix | Netflix | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Netflix.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Netflix.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Netflix.srs) |
| OneDrive | OneDrive | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/OneDrive.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/OneDrive.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/OneDrive.srs) |
| PayPal | PayPal | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/PayPal.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/PayPal.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/PayPal.srs) |
| Proxy | Common proxy rules | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Proxy.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Proxy.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Proxy.srs) |
| Spotify | Spotify | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Spotify.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Spotify.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Spotify.srs) |
| Talkatone | Talkatone | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Talkatone.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Talkatone.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Talkatone.srs) |
| Teams | Microsoft Teams | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Teams.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Teams.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Teams.srs) |
| Telegram | Telegram | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/Telegram.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Telegram.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/Telegram.srs) |
| X | X (Twitter) | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/X.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/X.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/X.srs) |
| YouTube | YouTube | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/YouTube.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/YouTube.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/YouTube.srs) |
| cn_domain | Mainland China domains | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/cn_domain.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/cn_domain.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/cn_domain.srs) |
| cn_ip | Mainland China IPs | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/cn_ip.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/cn_ip.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/cn_ip.srs) |
| cn_ip_nr | Mainland China IPs (no-resolve) | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/cn_ip_nr.txt) | — | — |
| tld-not-cn | Non-mainland TLDs | [.txt](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rule/tld-not-cn.txt) | [.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/tld-not-cn.json) | [.srs](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Sing/tld-not-cn.srs) |

> The sing-box versions under `Sing/` are generated automatically from `Rule/` by CI; do not edit them by hand. Rule types with no sing-box equivalent (`USER-AGENT`, `IP-ASN`) are dropped during conversion.

## Rewrite Modules

| Module | Description | Shadowrocket | Quantumult X |
| :--- | :--- | :--- | :--- |
| YouTubeNoAd | YouTube ad removal | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/YouTubeNoAd.sgmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/YouTubeNoAd.snippet) |
| BiliIntlClean | Bilibili international cleanup (removes trending / search discovery) | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/BiliIntlClean.sgmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/BiliIntlClean.snippet) |
| WeiboIntl | Weibo Lite ad removal | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/WeiboIntl.sgmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/WeiboIntl.snippet) |
| DiDiClean | DiDi ad removal | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/DiDiClean.sgmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/DiDiClean.snippet) |
| RedBook | Xiaohongshu ad / watermark removal | [.srmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/RedBook.srmodule) | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/RedBook.snippet) |
| NodeSeek | NodeSeek cookie capture + daily check-in | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/NodeSeek.sgmodule) | [.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/NodeSeek.js) |
| RedBook | Xiaohongshu ad / watermark removal | [.sgmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/RedBook.sgmodule) | — |
| NetInfo | Entry / exit IP info notification on network change (ported from xream) | [.srmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/NetInfo.srmodule) | — |
| Plugin2Rocket | Plugin conversion (Shadowrocket) | [.srmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/Plugin2Rocket.srmodule) | — |
| PluginHub2Rocket | Kelee plugin hub conversion (Shadowrocket) | [.srmodule](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/PluginHub2Rocket.srmodule) | — |
| PluginHub2QX | Kelee plugin hub conversion (Quantumult X, resource parser required) | — | [.snippet](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Rewrite/PluginHub2QX.snippet) |

## Scripts & Resources

| File | Description |
| --- | --- |
| [Script/NodeSeek.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/NodeSeek.js) | NodeSeek cookie capture + daily check-in (used with the NodeSeek module) |
| [Script/rednote.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/rednote.js) | Xiaohongshu ad / watermark removal (used with the RedBook module, from RuCu6) |
| [Script/youtube.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/youtube.js) | YouTube script |
| [Script/gpt-app.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/gpt-app.js) / [Script/gpt-web.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/gpt-web.js) | ChatGPT app / web scripts |
| [Script/netflix.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/netflix.js) | Netflix script |
| [Script/ippure.js](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Script/ippure.js) | IP purity check script |
| [Mock/reject-dict.json](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Mock/reject-dict.json) | Mock empty response |

## IP Info Lookup

Check the location, organization, attributes (broadcast / native) and risk score of your current IP, for reference only.

- Add the [shortcut](https://www.icloud.com/shortcuts/6ae49d67efef4eb898185d3b4cc8cf13) and see the notes inside it for usage.

![Example result](https://raw.githubusercontent.com/iab0x00/ProxyRules/dev/Resource/ippuretest.png)
