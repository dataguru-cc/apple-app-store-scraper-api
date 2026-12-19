# Apple App Store Scraper API

Scrape Apple App Store with a JSON API. This repo has working Python examples for DataGuru's Apple App Store scraper APIs: Apple App Store App Details and Apple App Store Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Apple App Store APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Apple App Store App Details](#apple-app-store-app-details) | Scrape Apple App Store app metadata, pricing, in-app purchases, ratings, version history, screenshots, video previews, privacy nutrition labels, reviews, and related apps. | $0.0022 | [https://dataguru.cc/apis/applestore-app/](https://dataguru.cc/apis/applestore-app/) |
| [Apple App Store Search](#apple-app-store-search) | Search the Apple App Store by keyword and scrape app results including bundle ID, title, developer, ratings, pricing, screenshots, and promo videos. | $0.0012 | [https://dataguru.cc/apis/applestore-search/](https://dataguru.cc/apis/applestore-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/apple-app-store-scraper-api.git
cd apple-app-store-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py applestore-app
```

## Examples

Every example covers all 2 Apple App Store APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O apple-app-store.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Apple App Store App Details

Scrape Apple App Store app metadata, pricing, in-app purchases, ratings, version history, screenshots, video previews, privacy nutrition labels, reviews, and related apps.

- Endpoint: `POST https://api.dataguru.cc/api/v1/applestore/app`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/applestore-app/
- Documentation: https://dataguru.cc/documentation/applestore-app/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `country` | string | no | Two-letter App Store country code (e.g. us, gb, de) Default: `us`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `target` | string | yes | Apple App Store app ID (e.g. 1232780281 or id1232780281) or full app URL |

**Response fields:** `app_data`, `metrics_and_releases`, `media_and_privacy`, `reviews`, `related_apps`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/applestore/app" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "1232780281"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "app_data": {
    "app_store_id": "389801252",
    "app_bundle_id": "com.burbn.instagram",
    "app_title": "Instagram",
    "subtitle": "Videos, creators & friends",
    "app_url": "https://apps.apple.com/us/app/instagram/id389801252",
    "description": "Little moments lead to big friendships. Share yours on Instagram. — From Meta Connect with friends, find other fans, and see what people around you are up to and into. Explore your interests and post what's going on, from your daily moments to life's highlights. Share what you’re up to and into: - Turn your life into a movie and discover short, entertaining videos on Instagram with Reels. - Keep…",
    "developer_name": "Instagram, Inc.",
    "developer_url": "https://apps.apple.com/us/developer/instagram-inc/id389801255",
    "developer_website": "http://instagram.com/",
    "developer_email": "",
    "seller": "Instagram, Inc.",
    "category_genre": "Photo & Video",
    "genres": [
      "Photo & Video",
      "Social Networking"
    ],
    "keywords": [
      "Photo & Video",
      "Social Networking",
      "Filters",
      "Friendship",
      "Social Media"
    ],
    "content_age_rating": "13+",
    "price": {
      "model": "Free with in-app purchases",
      "paid_price": 0.0,
      "currency": "USD"
    },
    "in_app_purchases": [
      {
        "name": "Instagram Badge",
        "price": "$4.99"
      },
      {
        "name": "Meta Verified Standard",
        "price": "$14.99"
      }
    ],
    "languages": [
      "English",
      "Bengali",
      "Croatian",
      "Czech",
      "Danish"
    ],
    "compatibility": [
      "iPhone Requires iOS 16.3 or later.",
      "iPad Requires iPadOS 16.3 or later.",
      "Apple TV Requires tvOS 26.0 or later."
    ],
    "copyright": "© 2018 Instagram, LLC.",
    "is_editors_choice": false
  },
  "metrics_and_releases": {
    "star_rating": 4.7,
    "total_rating_count": 29815872,
    "rating_breakdown": {
      "5_star": 25577679,
      "4_star": 2014841,
      "3_star": 701458,
      "2_star": 278259,
      "1_star": 1243635
    },
    "chart_position": "#3 in Photo & Video",
    "download_bracket": "",
    "current_version_number": "459.0.0",
    "release_date": "2026-07-20",
    "last_updated_date": "2026-12-14",
    "whats_new_release_notes": "Performance optimizations and stability improvements for a smoother, more reliable experience.",
    "download_size_mb": 738.5,
    "version_history": [
      {
        "version": "459.0.0",
        "date": "2026-12-14",
        "notes": "Performance optimizations and stability improvements for a smoother, more reliable experience."
      },
      {
        "version": "458.0.0",
        "date": "2026-12-07",
        "notes": "Performance optimizations and stability improvements for a smoother, more reliable experience."
      }
    ]
  },
  "media_and_privacy": {
    "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/88/4d/2c/884d2cda-c761-329c-3e84-81f427095b14/Prod-0-0-1x_U007epad-0-0-0-1-0-0-sRGB-85-220.png/1200x630wa.png",
    "preview_screenshots": {
      "phone": [
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/03/86/38/03863849-4a6c-5c2e-1b1f-40e5a113be39/1_iOS_6.5.jpg/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/29/e1/77/29e177b3-ca50-ff4c-66c9-5be00edb2021/2_iOS_6.5.jpg/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/37/94/e8/3794e8bd-2a05-0c9b-0055-468f7d0513ca/3_iOS_6.5.jpg/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/48/ef/14/48ef14e5-399f-9775-4791-68c1b7eaf401/4_iOS_6.5.jpg/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/4b/b5/c7/4bb5c757-b1a4-9772-5855-aebc74ddfee4/5_iOS_6.5.jpg/1284x2778bb.jpg"
      ],
      "tablet": [
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/2a/42/e5/2a42e57f-65c1-ef14-4a53-8f8c2282d2b5/13__Following_tab.png/2752x2064bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/27/59/4d/27594d0e-8208-ef54-ffbf-042f2319c394/13__Home.png/2752x2064bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/c1/45/3c/c1453c4c-11d4-8449-af9c-89859ace6eb2/13__Reels_comments.png/2752x2064bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/0d/90/62/0d906295-ba24-c297-7359-8e44916b2b0b/13__Stories.png/2752x2064bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/5d/30/17/5d3017ae-5916-446b-8e80-37973ff397ae/13__Direct.png/2752x2064bb.jpg"
      ]
    },
    "video_promo_link": "https://apptrailers.itunes.apple.com/itunes-assets/PurpleVideo221/v4/ee/86/c6/ee86c647-bb08-37d2-2b6b-304c18642f27/P1466534171_default.m3u8",
    "video_previews": [
      {
        "video_url": "https://apptrailers.itunes.apple.com/itunes-assets/PurpleVideo221/v4/ee/86/c6/ee86c647-bb08-37d2-2b6b-304c18642f27/P1466534171_default.m3u8",
        "poster_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleVideo221/v4/ab/af/d1/abafd1b4-0c04-1f4c-b28f-90ac5576decd/OBJECT_PROXY938f66a8-bc69-4f91-bd1b-15ed5a45376e_KEY_FRAME_OUTPUT_5033_OBJECT_PROXY938f66a8-bc69-4f91-bd1b-15ed5a45376e.png/886x1920bb.jpg"
      }
    ],
    "privacy_policy_url": "http://instagram.com/legal/privacy/",
    "app_privacy_nutrition_labels": {
      "data_used_to_track_you": [
        "Contact Info",
        "Identifiers",
        "Other Data"
      ],
      "data_linked_to_you": [
        "Health & Fitness",
        "Purchases",
        "Financial Info",
        "Location",
        "Contact Info"
      ],
      "data_not_linked_to_you": []
    },
    "accessibility": "The developer has not yet indicated which accessibility features this app supports. Learn More"
  },
  "reviews": {
    "editors_choice_notes": "",
    "user_reviews": [
      {
        "id": "13539617732",
        "title": "Questionable security and no human being to talk to about it!",
        "rating": 5,
        "author": "JJLin283",
        "date": "2025-12-21",
        "contents": "I wouldn’t be writing this review, if I had been capable of talking to actual person! In the middle of the night, while I was asleep, someone succeeded at hacking into one of my Instagram accounts…after only two failed attempts! At the time of the first two attempts, which, again, happened while I was asleep, Instagram sent codes to my phone. On the third attempt, a message was sent to me via…"
      },
      {
        "id": "11443389782",
        "title": "Creative and User-Enhancing Suggestions",
        "rating": 5,
        "author": "wucls",
        "date": "2024-07-01",
        "contents": "Dear Instagram Developers, I hope this message finds you well. I am writing to offer a few suggestions that I believe would greatly benefit and enhance the functionality of Instagram. Firstly, I propose the inclusion of a feature that would allow users to add music to their profiles. This addition would undoubtedly add a whole new dimension of creativity and personalization, empowering users to…"
      }
    ]
  },
  "related_apps": {
    "more_by_developer": [
      {
        "app_store_id": "6446901002",
        "app_bundle_id": "com.burbn.barcelona",
        "app_title": "Threads",
        "subtitle": "Join the conversation",
        "star_rating": 4.6,
        "app_url": "https://apps.apple.com/us/app/threads/id6446901002",
        "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/4d/39/35/4d3935f5-93a9-4140-2fc6-b7538f1123cc/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg"
      },
      {
        "app_store_id": "6738967378",
        "app_bundle_id": "com.burbn.basel",
        "app_title": "Edits: Video Editor",
        "subtitle": "Video maker from Instagram",
        "star_rating": 4.8,
        "app_url": "https://apps.apple.com/us/app/edits-video-editor/id6738967378",
        "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/69/df/33/69df33c4-2ff6-4e9d-2dab-718383f7eaf8/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg"
      }
    ],
    "similar_apps": [
      {
        "app_store_id": "447188370",
        "app_bundle_id": "com.toyopagroup.picaboo",
        "app_title": "Snapchat",
        "subtitle": "Share the moment!",
        "star_rating": 4.5,
        "app_url": "https://apps.apple.com/us/app/snapchat/id447188370",
        "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/33/bd/a4/33bda426-c27e-3da0-b837-22e18c277b56/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg"
      },
      {
        "app_store_id": "544007664",
        "app_bundle_id": "com.google.ios.youtube",
        "app_title": "YouTube",
        "subtitle": "Videos, Music and Live Streams",
        "star_rating": 4.7,
        "app_url": "https://apps.apple.com/us/app/youtube/id544007664",
        "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/bc/92/e3/bc92e3a6-f0e1-2854-1e6e-e5970df40031/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg"
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Apple App Store App Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Apple App Store Search

Search the Apple App Store by keyword and scrape app results including bundle ID, title, developer, ratings, pricing, screenshots, and promo videos.

- Endpoint: `POST https://api.dataguru.cc/api/v1/applestore/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/applestore-search/
- Documentation: https://dataguru.cc/documentation/applestore-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `country` | string | no | Two-letter App Store country code (e.g. us, gb) Default: `us`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `platform` | string | no | Target Apple platform (iphone, ipad, mac) Default: `iphone`. |
| `query` | string | yes | Search query term (e.g. notion, minecraft) or full Apple App Store search URL |

**Response fields:** `search_query`, `country`, `platform`, `total_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/applestore/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "notion"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "search_query": "spotify",
  "country": "us",
  "platform": "iphone",
  "total_results": 11,
  "results": [
    {
      "position": 1,
      "app_store_id": "324684580",
      "app_bundle_id": "com.spotify.client",
      "app_title": "Spotify: Music and Podcasts",
      "subtitle": "Songs, Playlists & Audiobooks",
      "developer_name": "Spotify",
      "app_url": "https://apps.apple.com/us/app/spotify-music-and-podcasts/id324684580",
      "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/05/31/5a/05315af8-03be-c4fe-dc90-1b3378e81907/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg",
      "star_rating": 4.8,
      "rating_count": "44M",
      "content_age_rating": "13+",
      "is_editors_choice": false,
      "price": {
        "model": "Free",
        "display_price": "Free",
        "is_free": true,
        "has_in_app_purchases": false
      },
      "editorial_tagline": "",
      "preview_screenshots": [
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/52/e0/c5/52e0c588-54d4-7f85-d6a9-c6b7c29f6bea/IOS_-_6.5_-_S01_-_EN_-_US.png/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/13/eb/dd/13ebdd39-b35a-1fae-a451-efa0bf6883d0/IOS_-_6.5_-_S02_-_EN_-_US.png/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/92/d5/63/92d5632a-bf6a-1145-f35a-e3edd26198a6/IOS_-_6.5_-_S02_-__U005bEnglish__U0028US_U0029_U005d.png/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/7d/a3/bc/7da3bca2-71a1-359f-acaa-4e764f49462b/IOS_-_6.5_-_S03_-_EN_-_US.png/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/c2/84/8d/c2848dfa-cad1-3463-b41d-7d5b7d8bd26b/IOS_-_6.5_-_S04_-_EN_-_US.png/1284x2778bb.jpg"
      ],
      "video_promo_link": ""
    },
    {
      "position": 3,
      "app_store_id": "835599320",
      "app_bundle_id": "com.zhiliaoapp.musically",
      "app_title": "TikTok - Videos, Shop & LIVE",
      "subtitle": "Watch, discover and stream!",
      "developer_name": "TikTok Ltd.",
      "app_url": "https://apps.apple.com/us/app/tiktok-videos-shop-live/id835599320",
      "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/c3/78/29/c378291e-b4fb-631d-5e79-9c7eac4d4e5c/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg",
      "star_rating": 4.7,
      "rating_count": "18M",
      "content_age_rating": "13+",
      "is_editors_choice": true,
      "price": {
        "model": "Free with in-app purchases",
        "display_price": "Free",
        "is_free": true,
        "has_in_app_purchases": true
      },
      "editorial_tagline": "Share your best videos",
      "preview_screenshots": [
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/8e/62/46/8e624667-07ca-3077-1d10-d3280af7cf3d/oIBiEALDg7vSpAA8ksZLbCAgixZPCPIksi6Ay.png/1242x2688bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/4a/a2/c2/4aa2c2f1-2107-401f-2c0a-cb7e57007cb7/441e43e3-89b2-4c48-8ebc-c5df7d15a31d_STEM_iOS_2688.png/1242x2688bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/ed/a1/94/eda194cc-bf67-1649-7eb7-1335ed7ce31d/6eccded7-462a-4aa7-9487-3ec05960d1dd_Mother_iOS_2688.png/1242x2688bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/e5/2b/75/e52b75e9-3ad4-f63b-b5c1-5948ab9c5d9d/fddb1f6c-e83a-4842-8aae-a5b5682ee5e8_Recipe_iOS_2688.png/1242x2688bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/f8/87/0d/f8870d8c-da94-e9b4-4b7c-229ffca3653b/e5879dad-3711-4211-a3e3-d5ad1d35a8a8_Winter_AI_iOS_2688.png/1242x2688bb.jpg"
      ],
      "video_promo_link": "https://apptrailers.itunes.apple.com/itunes-assets/PurpleVideo221/v4/25/ec/23/25ec2357-6a75-3fe7-a01d-9ecfd4633c59/P1530270508_default.m3u8"
    },
    {
      "position": 10,
      "app_store_id": "284035177",
      "app_bundle_id": "com.pandora",
      "app_title": "Pandora: Music & Podcasts",
      "subtitle": "Discover New Songs & Artists",
      "developer_name": "Pandora Media, LLC",
      "app_url": "https://apps.apple.com/us/app/pandora-music-podcasts/id284035177",
      "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/d3/4f/50/d34f5087-5531-4b79-014d-093ad6220fbf/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg",
      "star_rating": 4.8,
      "rating_count": "11M",
      "content_age_rating": "13+",
      "is_editors_choice": false,
      "price": {
        "model": "Free with in-app purchases",
        "display_price": "Free",
        "is_free": true,
        "has_in_app_purchases": true
      },
      "editorial_tagline": "Now on HomePod",
      "preview_screenshots": [
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/a1/3a/aa/a13aaaf8-0139-7ead-3637-19d6320906d8/Pandora_Media_Pandora_US_iOS_SS-Mockups_261123_01.png/1320x2868bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/af/56/e6/af56e610-5b8b-121e-3ed0-310a6970e26f/Pandora_Media_Pandora_US_iOS_SS-Mockups_261123_02.png/1320x2868bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/1d/55/c7/1d55c790-0b67-cfa5-c29c-46376716ec68/Pandora_Media_Pandora_US_iOS_SS-Mockups_261123_03.png/1320x2868bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/44/07/be/4407be32-e3b0-125f-4684-fa766168042d/Pandora_Media_Pandora_US_iOS_SS-Mockups_261123_04.png/1320x2868bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/d9/fb/72/d9fb72e6-eb51-bb4a-51e6-754402f2ad86/Pandora_Media_Pandora_US_iOS_SS-Mockups_261123_05.png/1320x2868bb.jpg"
      ],
      "video_promo_link": ""
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Apple App Store Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
