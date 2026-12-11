# Meta Ad Library API: search Facebook and Instagram ads, list an advertiser's ads

**Meta Ad Library API · Facebook ads search · Instagram ads search · competitor ads · ad creative, landing page and run dates.**

Examples for the [okdata](https://okdata.online/?src=gh-meta-ads) Meta Ad Library API: search the ads running on Facebook, Instagram and Messenger by keyword, or list every ad one brand runs, with one API key. No Facebook login, no cookies and no browser.

[Sign up free ($0.20 of free credit)](https://okdata.online/signup/?src=gh-meta-ads) · [All Meta endpoints](https://okdata.online/apis/meta/?src=gh-meta-ads) · [Use it from Claude, Cursor or any MCP client](https://okdata.online/mcp/?src=gh-meta-ads)

## Endpoints

| Endpoint | What it returns | Price | Path |
|---|---|---|---|
| [Ad Library search](https://okdata.online/apis/meta/ads/search/?src=gh-meta-ads) | Ads matching keywords: advertiser, headline, copy, images and videos, landing page, call to action, platforms, first and last shown dates. Filter by country, active or stopped, image or video. | $0.005 a call | `GET /v1/meta/ads/search` |
| [Advertiser ads](https://okdata.online/apis/meta/advertisers/ads/list/?src=gh-meta-ads) | The ads one Facebook page runs, by page ID or name. | $0.005 a call | `GET /v1/meta/advertisers/ads/list` |
| [Ad detail](https://okdata.online/apis/meta/ads/get/?src=gh-meta-ads) | One ad by its Ad Library ID. | $0.005 a call | `GET /v1/meta/ads/get` |

## Quick start

```bash
export OKDATA_API_KEY=okd_...
curl -G "https://api.okdata.online/v1/meta/ads/search" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=portable espresso' -d country=US
```

The list is in `data.items`; pass `page.next_cursor` back as `cursor` for the next page (about 30 ads a page, one call each).

## Example: holiday ads still running after the holiday

[stale_ads.py](stale_ads.py) searches active ads for a phrase and prints the ones that still mention it, oldest first:

```bash
python3 stale_ads.py "cyber monday" --country US --pages 6
```

On 2026-12-03, three days after Cyber Monday, 53 of 72 active US ads it found still mentioned Cyber Monday, and the oldest had first run in November 2023. Write-up: [Cyber Monday ended on Monday. On Thursday, 53 Meta ads still say it's on](https://dev.to/connho/cyber-monday-ended-on-monday-on-thursday-53-meta-ads-still-say-its-on-4oj6).

Swap the phrase for "black friday", "christmas" or your own brand name to audit your ads or a competitor's.

## Use it from AI (MCP)

```bash
claude mcp add --transport http --scope user okdata https://api.okdata.online/mcp --header "Authorization: Bearer $OKDATA_API_KEY"
```

Then ask in plain words, for example "what ads is Stanley 1913 running on Instagram in the US right now".

## 中文说明

**Meta 广告库 API · Facebook / Instagram 广告搜索 · 竞品广告监控 · 广告素材、落地页与投放时间。**

okdata 的 Meta 广告库接口示例：按关键词搜 Facebook、Instagram、Messenger 上在投的广告，或列出某个品牌主页的全部广告，一个 API Key 调用，不用登录 Facebook、不用 Cookie。适合出海和跨境卖家看竞品素材。中文文档：https://okdata.online/zh/apis/meta/?src=gh-meta-ads · 新 key 自带 $0.20 试用额度：https://okdata.online/zh/signup/?src=gh-meta-ads

## License

MIT. The data comes from the okdata API; its terms apply to API use.
