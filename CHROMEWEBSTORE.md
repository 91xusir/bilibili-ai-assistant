# Chrome Web Store Listing — Bilibili AI 视频助手

> Last Updated: 2026-12-19
>
> **Chrome Web Store item ID:** `mkbcalnbhbpooaffgloionhlfbbphfaf`
> **Developer dashboard:** https://chrome.google.com/webstore/devconsole/68dfd556-99e8-45a4-9f20-202669a37c70/mkbcalnbhbpooaffgloionhlfbbphfaf/edit
> **当前状态：待审核（Submitted，2026-12-19）**
> **商店链接（审核通过并自动发布后生效）：** https://chromewebstore.google.com/detail/mkbcalnbhbpooaffgloionhlfbbphfaf

## Store Listing

**Extension Name** [REQUIRED]

Bilibili AI 视频助手

**Short Description** [REQUIRED]

AI 字幕分析: 视频总结 / 时间轴, 广告识别与跳过

> 来源：`dist/manifest.json` 的 `description`（由扩展软件包自动带入商店，不在后台单独填写）。中文约 30 字符，远低于 132 字符上限。

**Detailed Description** [REQUIRED]

```text
在哔哩哔哩视频页右侧显示一个基于字幕的内容助手：自动整理带时间点的章节总结，提供可点击跳转的完整字幕时间轴，并识别口播广告片段、在播放到广告时自动跳过。

主要功能
• 视频总结：AI 根据视频字幕生成概览和按章节划分的要点，每个章节带有时间点；点击时间徽章即可跳转到视频对应位置，也可以把点击文本的行为改为复制。
• 时间轴：显示全部字幕，当前字幕随播放高亮；识别为广告的片段会标红。
• 广告识别与跳过：根据字幕识别口播广告、赞助商推广、商品带货等片段，可设置最短广告时长以减少误判；默认自动跳过，也可以改为播放到广告时弹出确认提示。
• 导出：总结可导出为 Markdown 文件，时间轴可导出为 JSON 文件，便于保存和分享。
• 两种 AI 接入方式：默认使用 Kimi 网页版——先在浏览器登录 kimi.com，即可在选项页获取授权，无需填写 API Key；也可以在选项页选择「OpenAI 兼容接口」，填写自己的接口地址、API Key 和模型名称（如 DeepSeek、通义千问、OpenAI 等，实际可用模型取决于你配置的接口）。
• 缓存与开关：工具栏弹窗可快速开关自动总结、自动识别广告、自动跳过、点击文本行为与缓存；选项页可设置缓存保留时长，并按视频搜索、清理字幕与总结/广告缓存。

使用方法
1. 安装后打开任意带有 CC 字幕的哔哩哔哩视频页（https://www.bilibili.com/video/...）。
2. 首次使用 Kimi 网页版时，请先在浏览器中登录 kimi.com，然后打开扩展的选项页点击「重新获取授权」；如果使用 OpenAI 兼容接口，请切换到该方式并填写接口地址、API Key 和模型，保存后再点击「测试连接」。
3. 打开视频页后，右侧会出现面板。字幕加载完成后，扩展会根据你的开关自动生成总结并识别广告；也可以点击面板右下角的重新生成按钮手动触发。点击时间徽章或在时间轴中点击字幕即可跳转到对应播放位置。
4. 如需调整功能，点击浏览器工具栏中的扩展图标使用快捷开关，或进入「完整设置」修改 AI 接口与缓存。

隐私说明
本扩展只在哔哩哔哩视频页和 kimi.com 页面工作。为了生成结果，扩展会把当前视频的标题、UP 主名称、时长和字幕文本发送给你所使用或配置的 AI 服务（默认 Kimi 网页版；或你自己填写的 OpenAI 兼容接口），并在使用 Kimi 时保存你的 Kimi 登录令牌以代表你发起请求。扩展不会把数据发送给开发者；没有开发者服务器，没有统计、广告或跟踪代码，不会出售或共享用户数据用于营销。字幕、总结/广告结果与设置只保存在你的本机浏览器中，可以在选项页清理缓存，或通过卸载扩展／清除扩展数据删除。详细说明请阅读隐私权政策：https://91xusir.github.io/bilibili-ai-assistant/privacy.html
请注意：扩展需要视频具有可用字幕才能分析；没有字幕的视频无法生成总结或时间轴。AI 生成内容仅供参考，可能存在不准确；广告识别可能漏判或误判，自动跳过前请注意确认当前设置。

支持与反馈
遇到问题或有功能建议，欢迎在 GitHub 提交 Issue：https://github.com/91xusir/bilibili-ai-assistant/issues
或发送邮件至：xingctd@gmail.com

版本 1.2.0
本扩展为独立开发的第三方工具，与哔哩哔哩、Kimi 及其他 AI 服务商没有隶属或合作关系；文中出现的名称仅用于说明用途或兼容性。
```

**Category** [REQUIRED]

工具（Tools）

**Single Purpose** [REQUIRED]

```text
This extension has one narrow purpose: to add a subtitle-based AI assistant to Bilibili video pages (https://www.bilibili.com/video/*) that summarizes the video and helps the user navigate it. On such a page it shows a panel beside the video and uses the video's title, uploader, duration and subtitle text to produce (1) a chaptered summary with an overview and clickable timestamps, (2) a clickable subtitle timeline that follows playback, and (3) start/end times of spoken ad segments so playback can skip or confirm them. Every feature uses the same subtitle data of the current video for this single goal. It does not download or modify videos, run on other sites, block third-party ads, or provide unrelated services. When the default Kimi provider is used, a kimi.com tab is used only for the AI request.
```

**Primary Language** [REQUIRED]

中文（中国）

## Graphics & Assets

| Asset | Dimensions | Status | Filename |
|-------|-----------|--------|----------|
| Store Icon [REQUIRED] | 128×128 PNG | ✅ Ready | `store-assets/icon-128.png` |
| Screenshot 1 [REQUIRED] | 1280×800 PNG (RGB/24-bit, no alpha) | ✅ Ready | `store-assets/screenshot-1-1280x800.png` |
| Screenshot 2 [RECOMMENDED] | 1280×800 or 640×400 | ⬜ Not created | |
| Small Promo Tile [RECOMMENDED] | 440×280 PNG (RGB, no alpha) | ✅ Ready | `store-assets/promo-small-440x280.png` |
| Marquee Promo Tile | 1400×560 | ⬜ Not created | |

### Screenshot Notes

- `screenshot-1-1280x800.png`：1280×800 RGB PNG，符合“JPEG 或 24 位 PNG（无 alpha 透明层）”。左侧为功能文案，右侧为扩展在哔哩哔哩视频页右侧栏的**真实界面截图**（源自 `readme/screenshot.png`，未改动界面内容），底部标注“真实界面 · 哔哩哔哩视频页右侧面板”。用于展示视频总结面板。
- `promo-small-440x280.png`：可选小型宣传图块，440×280 RGB PNG，仅品牌与功能要点，无虚假界面。
- 生成脚本保存在 `store-assets/make_assets.py`（可重复生成）；商店图标为原创深色圆角方块 + 青色播放键 + 星芒，不使用任何官方商标或 Logo。

## Permissions Justification

> 以下为开发者后台「隐私权 → 需请求权限的理由」逐项填写的原文（英文，便于审核团队阅读）。

| Permission | Type | Justification |
|------------|------|---------------|
| storage | permissions | Used to save the extension's own settings and on-device cache: feature toggles (auto summary, ad detection/skipping, click behaviour, cache TTL), the optional OpenAI-compatible API base URL, API key and model name, the user's Kimi refresh/access tokens needed for the default Kimi web provider, and per-video cached subtitles, summaries and ad results so they can be shown again without repeating requests. All data stays in chrome.storage.local / chrome.storage.session in the user's browser profile; it is never sent to the developer and is not synced to a Google account. Uninstalling the extension or clearing its data removes it. |
| scripting | permissions | Used only for the optional Kimi web provider on kimi.com pages. When the user chooses Kimi, the extension runs a small bundled function in a kimi.com tab to read the user's existing Kimi login token and, when needed, to send the streaming chat request from that same origin. No script is injected into bilibili.com or any other site by this permission (the Bilibili panel is a manifest-declared content script limited to https://www.bilibili.com/video/*). This is necessary because Kimi's web API requires the user's kimi.com session; without it the default key-free provider could not work. |
| tabs | permissions | Used for the Kimi web provider's temporary chat tab: to find an already-open kimi.com tab (query filtered to https://www.kimi.com/*), open a background kimi.com tab when needed, wait for it to finish loading, verify it is still open, close the temporary authorization tab, and clean up the temporary Kimi chat. Also used when the user clicks "Open kimi.com login" in the options page. The extension does not read the URLs, titles or contents of unrelated tabs. |
| https://*/* | host_permissions | This HTTPS host permission is needed because the extension talks only to HTTPS services, and the AI endpoint is chosen by the user at runtime. It is used for: (1) Bilibili APIs (api.bilibili.com) and Bilibili subtitle hosts, to fetch the current video's title, uploader, duration and subtitles with the user's Bilibili login cookies; (2) kimi.com APIs, when the default Kimi web provider is chosen, to refresh the login token and create, stream and delete the temporary chat; (3) the OpenAI-compatible API endpoint whose Base URL the user types in the options page (for example https://api.openai.com/v1 or another compatible provider). That host cannot be known at build time because the field is configurable, and requests go only to the exact Base URL the user saved. The declared content script still runs only on https://www.bilibili.com/video/*. No request is made to any other host, and nothing is sent to the developer. |

### Notes on <all_urls> permission warning

`host_permissions: ["https://*/*"]` 是源码 `AGENTS.md` 明确要求保留的设计（可配置的 OpenAI 兼容接口、Kimi 与 Bilibili 三类 HTTPS 目标在运行时决定）。已在理由中逐项说明用途；如果审核要求收窄，后续可考虑改为 `optional_host_permissions` 并在用户填写接口地址时动态申请。

## Privacy & Data Use

### Data Collection

**Does the extension handle user data?** Yes — locally and via the user-selected third-party services. It does **not** send anything to the developer.

> 依据 Chrome Web Store 用户数据 FAQ：即使仅在本地处理或存储，也必须披露处理的数据类型。以下按后台「隐私权 → 数据使用」复选框填写。

| Data Type | Collected / Handled? | Transmitted Off-Device? | Purpose | Shared with Third Parties? |
|-----------|----------------------|------------------------|---------|----------------------------|
| 个人身份信息 Personally identifiable info | No | No | — | No |
| 健康信息 Health info | No | No | — | No |
| 财务和付款信息 Financial info | No | No | — | No |
| 身份验证信息 Authentication info | **Yes** | Yes — only to the service that issued it | Store the user's Kimi refresh/access tokens to call Kimi's web API on the user's behalf; store the user-configured API key and send it as an Authorization header only to the endpoint the user entered | Only the respective service (kimi.com or the user's configured endpoint), for authentication. Never to the developer. |
| 个人通讯 Personal communications | No | No | — | No |
| 位置 Location | No | No | — | No |
| 网络记录 Web history | **Yes** | Yes — current video page info is sent to the user-selected AI service; cache stays local | Read the current Bilibili video ID from the page URL and cache per-video subtitle metadata/title/results locally to provide the panel, timeline and summary and avoid duplicate requests | Only the user-selected AI service receives the current video's title/uploader/duration/subtitles to generate the requested result. Never to the developer. |
| 用户活动 User activity | No | No | — | No |
| 网站内容 Website content | **Yes** | Yes — to the user-selected AI service | Send the current video's title, uploader name, duration and subtitle text to the AI service chosen/configured by the user to generate a chapter summary and detect spoken advertising segments | Only the user-selected AI service (default Kimi at kimi.com, or the OpenAI-compatible endpoint the user configured). Never to the developer. |

**Dashboard checkboxes to tick:** 身份验证信息、网络记录、网站内容.

**Notes / rationale:**

- 身份验证信息：Kimi 的 `refresh_token` / `access_token` 以及用户配置的 API Key 属于凭证。扩展在本地保存，只向凭据所属服务（kimi.com 或用户自己填写的接口地址）发送认证信息。
- 网络记录：扩展只在哔哩哔哩视频页读取当前视频编号，并在本机按视频缓存标题、UP 主、时长、字幕与结果；不建立跨站浏览历史，不向开发者传输。
- 网站内容：标题、UP 主、时长、字幕文本属于页面内容；为完成用户请求的总结/广告识别，发送给用户选择或配置的 AI 服务。
- 其他类别不适用：扩展不读取无关标签页、不监控鼠标/键盘/滚动、不收集健康/财务/位置/个人通讯/身份信息（不收集用户姓名、邮箱等）。

### Data Use Certification

- [x] Data is NOT sold to third parties
- [x] Data is NOT used for purposes unrelated to the extension's core functionality
- [x] Data is NOT used for creditworthiness or lending purposes

> 后台三个认证复选框全部勾选。我们的政策第 5、6 节明确承诺不出售、不用于广告/画像/信用评估/无关用途。

## Privacy Policy

**Privacy Policy URL** [REQUIRED]

https://91xusir.github.io/bilibili-ai-assistant/privacy.html

- 源文件：`docs/privacy.html`（中文正文 + English summary）；落地页 `docs/index.html`。
- 托管：GitHub Pages，仓库 `91xusir/bilibili-ai-assistant`，`main` 分支 `/docs` 目录。
- 页面不加载任何第三方字体、脚本、统计或广告，仅本地 CSS。

## Distribution

**Visibility**: 公开发布（Public）
**Regions**: 所有地区
> 如不希望公开搜索，可改为 Unlisted；本次按“上架到 Chrome 应用商店”的目标选择 Public。

## Developer Info

**Publisher Name** [REQUIRED]: 91xusir
**Contact Email** [REQUIRED]: xingctd@gmail.com（与现有发布者账号一致；由后台账号信息带入）
**Support URL / Email** [RECOMMENDED]: https://github.com/91xusir/bilibili-ai-assistant/issues
**Homepage URL** [RECOMMENDED]: https://91xusir.github.io/bilibili-ai-assistant/
**Privacy Policy URL**: https://91xusir.github.io/bilibili-ai-assistant/privacy.html

## Version History

| Version | Date | Changes | Status |
|---------|------|---------|--------|
| 1.2.0 | 2026-12-19 | 首次提交 Chrome Web Store。基于 package.json 版本 1.2.0；包含视频章节总结、可点击字幕时间轴、口播广告识别与跳过、Markdown/JSON 导出、Kimi 网页版与 OpenAI 兼容接口两种 AI 接入方式。 | 待审核（Submitted） |

## Review Notes

### 测试说明（供审核，不公开）

- 安装扩展后打开任意有 CC 字幕的哔哩哔哩视频页，例如 `https://www.bilibili.com/video/BV1pn8E6iEPD/`（或任选带字幕的视频），页面右侧会出现「Bilibili AI 视频助手」面板。
- 无需开发者提供的测试凭据：
  - **默认 Kimi 网页版**：在浏览器中登录任意 kimi.com 账号；在扩展选项页点击「重新获取授权」；回到视频页，面板会自动加载字幕并生成总结。首次授权时扩展可能在后台打开/复用 kimi.com 标签页。
  - **OpenAI 兼容接口**：在扩展选项页选择「OpenAI 兼容接口」，填写审核方自己的 Base URL、API Key 与模型名称，点击「保存设置」和「测试连接」，再回到视频页生成。
- 若视频没有可用字幕，面板会提示「该视频没有可用的 CC 字幕」，这是预期行为。
- 「重新生成」按钮（面板右下角 ⟳）可手动触发总结；时间轴页的重新生成按钮仅触发广告识别；导出按钮（⤓）导出当前标签页内容；工具栏弹窗可切换功能开关。

### Known Issues / Limitations

- 仅支持哔哩哔哩视频页 (`https://www.bilibili.com/video/*`)；依赖视频自带或可取得的 CC 字幕，没有字幕的视频无法分析。
- 默认 Kimi 网页版依赖用户在浏览器中登录 kimi.com，且使用了其网页端接口（非官方公开开发者 API）；接口变化可能导致 Kimi 方式失效。用户可切换 OpenAI 兼容接口。
- 广告识别只基于字幕文本，可能漏判或误判；用户可调整最短广告时长或关闭自动跳过。
- 扩展未在 manifest 中声明 `icons`（工具栏使用 Chrome 默认字母图标）；商店 128×128 图标作为商品详情资源上传。后续版本可在 manifest 补充图标。
- `host_permissions: ["https://*/*"]` 范围较广（设计需要，支持任意 OpenAI 兼容端点），审核时可能需要额外说明；理由已逐项解释。提交时控制台弹出「发布将被推迟」提示：因「所有网站的权限」可能必须接受深入审核、发布时间可能延迟；选择「提请审核」后成功提交。

### Submission Record

- 2026-12-19：开发者后台账号 xingctd@gmail.com 下新建商品（ID `mkbcalnbhbpooaffgloionhlfbbphfaf`），上传 `bilibili-ai-assistant-v1.2.0.zip`（38,061 字节，SHA-256 `3DED8EE51BA51B50AFD9EB45FADF61005A8D59D4D3B65814644499BE6C57A40A`），软件包版本 1.2.0。
- 已填写：说明（1,507 字符）、类别「工具」、语言「中文（中国）」、商店图标 128×128、屏幕截图 1280×800、小型宣传图块 440×280、首页网址、支持信息网址；已保存隐私权：单一用途、4 项权限理由、数据使用（身份验证信息/网络记录/网站内容）、3 项有限使用认证、隐私权政策网址；已保存测试说明。
- 分发：免费；公开；所有地区。
- 已点击「提请审核」并确认，控制台显示状态「待审核」、提示「已提交此项内容。」；提交时的「审核通过后自动发布」选项为勾选状态。
- 待 Google 审核；审核通过前，Chrome 应用商店公开链接不会生效。

### Rejection History

无（首次提交，审核中）。
