# V79 RELEASE deployment checks

RELEASE `f7e4a826138b5124924c6e001a56e3895d27b02c`. A `d47a0bbad87141bad48afb2e17464d31b871609f` and B `f7e4a826138b5124924c6e001a56e3895d27b02c` were pushed together; no separate deployment of A.

- [Machine readability 50894972468](https://github.com/Kot141078/kot141078.github.io/actions/runs/50894972468): `head_sha=f7e4a826138b5124924c6e001a56e3895d27b02c`, branch main, event `push`, attempt 1, conclusion **success**, 2026-12-21T20:44:41Z to 2026-12-21T20:45:24Z. Jobs: validate `157100536493` success.
- [pages build and deployment 50894969635](https://github.com/Kot141078/kot141078.github.io/actions/runs/50894969635): `head_sha=f7e4a826138b5124924c6e001a56e3895d27b02c`, branch main, event `dynamic`, attempt 1, conclusion **success**, 2026-12-21T20:44:40Z to 2026-12-21T20:45:30Z. Jobs: build `157100536259` success, report-build-status `157100808393` success, deploy `157100808449` success.

Production observation: 2026-12-21T20:46:37.907575+00:00. 760 cache-busted GET resources, all final HTTP200 and decompressed bodies equal Git content at RELEASE. Covered421 HTML resources,258 JPEGs,16 PNGs,35 WebP files,13 JSON endpoints,14 XML resources and the remaining published text/vector/discovery resources. Coverage includes all386 sitemap members,40 affected tag routes/noindex, five new pages/covers, related navigation pages, home/Diary/archive/Start here/themes/cornerstones/search data, all machine Diary outputs,281-item feed, nine audiobook feeds, all four maps, robots, protected publications/books and old galleries/covers.

Semantic results:281 records; latest0281/2026-11-30/claudius-got-an-ai-boss; new order0281–0277 followed by unchanged0276–0001;96 per-paragraph matches;28 raw tag occurrences;0280 all7 raw tags and six direct links;0281 exactly3 body references with label=href;0279 November15 everywhere. Root sitemap386 unique equals committed sorted set;SHA-256 `591d09da0bdab90b7a947b34fe754baf71bed5f413d3ff7dbe691687dfb26f81`. Source/intake/destination/Git/HTTP image bytes identical5/5. Canonical,Open Graph,BlogPosting.sameAs/date/image fields passed. Twenty RELEASE screenshots were pixel-identical to local counterparts and inspected. No overflow or console/page error.

One initial observation for https://ivankotov.eu/diary/i-think-many-people-still-underestimate-one-of-the-softest-and-strongest-signals-in-ai/ returned503 at2026-12-21T20:46:26Z. The next fresh GET at20:46:36Z returned200 and SHA-256 `2748dfded426fe63c150a775994ca200f9143f0bdf59b1c250eb89de65f43629`, equal to Git. This was within the allowed five-minute HTTP observation window; no Actions retry occurred. All other resources matched on first observation.

## Visual receipt manifest

Viewports are1440x900,390x844 and supplementary360x844;full-page screenshots may be taller. The seven A4 pages were rendered and visually inspected, with all five latest cards present and no blank/clipped page. Raw receipts remain outside Git.

| Phase | Receipt | Bytes | SHA-256 |
| --- | --- | --- | --- |
| LOCAL | after-local-home-desktop-1440x900.png | 1374991 | 6489697dc5b5c5c05256b82bfbb89fdb65f7972c7578983ec8d2820439463fbe |
| LOCAL | after-local-home-mobile-390x844.png | 1196639 | 2771044ff7e9d26847b1838ff956a79ca795cb0ecd41de1a82c2ebdda69515ac |
| LOCAL | after-local-diary-desktop-1440x900.png | 1997725 | 625afe544c671ddaced6f70dab014a2731b87e2dea6eb5a51c979f8b1eb88bf6 |
| LOCAL | after-local-diary-mobile-390x844.png | 1882047 | 62286fae8971846b022ec6b85b24fbe7eeb8ffdb22464c8c733308aba340f878 |
| LOCAL | after-local-diary-archive-desktop-1440x900.png | 127524 | 0ae302abf486f4b4ac5a210c16f718915f40b3cbe8320803c67411c1b0fe4665 |
| LOCAL | after-local-diary-archive-mobile-390x844.png | 55508 | b729a8914e600b9f2a2abb31e1878db7abf32a5b57b50cd1181b670d54f53cb0 |
| LOCAL | after-local-diary-start-here-desktop-1440x900.png | 736112 | e01a888e28c0e6277ac25beef9da05947cd78a9ddeb52607cc0ce7f26d80c1e6 |
| LOCAL | after-local-diary-start-here-mobile-390x844.png | 637665 | f55582562234ad0515074c6fa457340f555afde0a91635f52732f19cc6df1f4b |
| LOCAL | after-local-entry0277-desktop-1440x900.png | 1545307 | 99e88c38580279867e83d952d5689f6782671731730e85cb6e86399b2e9afc81 |
| LOCAL | after-local-entry0277-mobile-390x844.png | 461145 | 3e6fff5caca722d6fc18c3ffc77759043f261ce2a43c2f93cbf28e8e25217c97 |
| LOCAL | after-local-entry0278-desktop-1440x900.png | 2519768 | 77f4c4b22fa439afde345c96a38aadb3cab63b6a560aecea4a51bdf28239101e |
| LOCAL | after-local-entry0278-mobile-390x844.png | 600109 | b637b9ded477543e418e36b8190e43afae8957035e1516fd1c13c1b9449843a4 |
| LOCAL | after-local-entry0279-desktop-1440x900.png | 1849985 | 7dca573c63812fba8eb00f1bef3b9771dac9fa30ec2822b5dcb88fd36ff0bb56 |
| LOCAL | after-local-entry0279-mobile-390x844.png | 544247 | 03bae71d0ad3b3ca0d33896e96d63488c79ce18591769c8db8e555a28c616137 |
| LOCAL | after-local-entry0280-desktop-1440x900.png | 1752372 | 4b01080923e6d9f156e6ecc5adc2652b9f27cd00b82ae9d8ae77fb1ca934504a |
| LOCAL | after-local-entry0280-mobile-390x844.png | 463869 | 7e93dd7eba359c21e865ed6dac35c79b6b5ca667256fc830cd23343254be40f3 |
| LOCAL | after-local-entry0281-desktop-1440x900.png | 1261507 | 8bdb5f75cd43d4419355c9b8241aa94a2070541b38262aac6f436604f589dfe0 |
| LOCAL | after-local-entry0281-mobile-390x844.png | 426274 | b25df3893463786bbd77eddb982803f44e597d333864d5edbab13d856d421ef5 |
| LOCAL | after-local-entry216-desktop-1440x900.png | 2713220 | c0056b114c91cd66a07b9892ea5da246acc77ce37102230644deda921d6b5ffe |
| LOCAL | after-local-entry216-mobile-390x844.png | 1005202 | af54b90b55597b0056f9e8198ad881bf9717832a9f99c836c7919753d1151d2b |
| LOCAL | after-local-entry233-desktop-1440x900.png | 2042980 | e525b422dbce7551e954f13bbc21d6d61f1360338be5c9a00a788b4ed4972221 |
| LOCAL | after-local-entry233-mobile-390x844.png | 743501 | e37a25843e0ac75a556d6988c983e8ddc33f4509d8aeebe2a654e2ad1a037229 |
| LOCAL | after-local-entry263-desktop-1440x900.png | 2437248 | 3425df9011b2d036a77e7b69ae038f59c95d398e220a55c2e52f71dfe825e043 |
| LOCAL | after-local-entry263-mobile-390x844.png | 582184 | 7de170e3604a95937a47df5a474b89fe73e8acacad4f2b04de6072196f53d96f |
| LOCAL | after-local-entry274-desktop-1440x900.png | 1775700 | 558a466506c72119ba81e02a99fb3767502482cda81dff49e50d4dc9aaee0b33 |
| LOCAL | after-local-entry274-mobile-390x844.png | 566592 | 5d25d9356764bd9209bbaa6b218c63d50c7f93c3c70175762407f29387febffb |
| LOCAL | local-entry0280-360x844.png | 447741 | e273e6c197f1d516e497a8e9b0104948a4bf8783c91c6e08be5ebae188aaf6b3 |
| LOCAL | local-entry0281-360x844.png | 415700 | 287ca8129af63321499b392fcaf20336e97f5bf8a7c37e0d2018f6bf62101b19 |
| LOCAL | after-local-diary-print-a4.pdf | 9463878 | 22c1bb25d316c5253989e5c030c8ee307e4ec48f01385b874fb278ea8964499a |
| RELEASE | release-remote-home-desktop-1440x900.png | 1374991 | 6489697dc5b5c5c05256b82bfbb89fdb65f7972c7578983ec8d2820439463fbe |
| RELEASE | release-remote-home-mobile-390x844.png | 1196639 | 2771044ff7e9d26847b1838ff956a79ca795cb0ecd41de1a82c2ebdda69515ac |
| RELEASE | release-remote-diary-desktop-1440x900.png | 1997725 | 625afe544c671ddaced6f70dab014a2731b87e2dea6eb5a51c979f8b1eb88bf6 |
| RELEASE | release-remote-diary-mobile-390x844.png | 1882047 | 62286fae8971846b022ec6b85b24fbe7eeb8ffdb22464c8c733308aba340f878 |
| RELEASE | release-remote-diary-archive-desktop-1440x900.png | 127524 | 0ae302abf486f4b4ac5a210c16f718915f40b3cbe8320803c67411c1b0fe4665 |
| RELEASE | release-remote-diary-archive-mobile-390x844.png | 55508 | b729a8914e600b9f2a2abb31e1878db7abf32a5b57b50cd1181b670d54f53cb0 |
| RELEASE | release-remote-diary-start-here-desktop-1440x900.png | 736112 | e01a888e28c0e6277ac25beef9da05947cd78a9ddeb52607cc0ce7f26d80c1e6 |
| RELEASE | release-remote-diary-start-here-mobile-390x844.png | 637665 | f55582562234ad0515074c6fa457340f555afde0a91635f52732f19cc6df1f4b |
| RELEASE | release-remote-entry0277-desktop-1440x900.png | 1545307 | 99e88c38580279867e83d952d5689f6782671731730e85cb6e86399b2e9afc81 |
| RELEASE | release-remote-entry0277-mobile-390x844.png | 461145 | 3e6fff5caca722d6fc18c3ffc77759043f261ce2a43c2f93cbf28e8e25217c97 |
| RELEASE | release-remote-entry0278-desktop-1440x900.png | 2519768 | 77f4c4b22fa439afde345c96a38aadb3cab63b6a560aecea4a51bdf28239101e |
| RELEASE | release-remote-entry0278-mobile-390x844.png | 600109 | b637b9ded477543e418e36b8190e43afae8957035e1516fd1c13c1b9449843a4 |
| RELEASE | release-remote-entry0279-desktop-1440x900.png | 1849985 | 7dca573c63812fba8eb00f1bef3b9771dac9fa30ec2822b5dcb88fd36ff0bb56 |
| RELEASE | release-remote-entry0279-mobile-390x844.png | 544247 | 03bae71d0ad3b3ca0d33896e96d63488c79ce18591769c8db8e555a28c616137 |
| RELEASE | release-remote-entry0280-desktop-1440x900.png | 1752372 | 4b01080923e6d9f156e6ecc5adc2652b9f27cd00b82ae9d8ae77fb1ca934504a |
| RELEASE | release-remote-entry0280-mobile-390x844.png | 463869 | 7e93dd7eba359c21e865ed6dac35c79b6b5ca667256fc830cd23343254be40f3 |
| RELEASE | release-remote-entry0281-desktop-1440x900.png | 1261507 | 8bdb5f75cd43d4419355c9b8241aa94a2070541b38262aac6f436604f589dfe0 |
| RELEASE | release-remote-entry0281-mobile-390x844.png | 426274 | b25df3893463786bbd77eddb982803f44e597d333864d5edbab13d856d421ef5 |
| RELEASE | release-entry0280-360x844.png | 447741 | e273e6c197f1d516e497a8e9b0104948a4bf8783c91c6e08be5ebae188aaf6b3 |
| RELEASE | release-entry0281-360x844.png | 415700 | 287ca8129af63321499b392fcaf20336e97f5bf8a7c37e0d2018f6bf62101b19 |


The report-head FINAL SHA and its subsequent exact-head workflows, full production readback, public-report byte checks and final synchronized Git state are recorded after publication in the external closeout. They are not pre-claimed here. A final deployment failure requires a stop without retries or corrective commits.
