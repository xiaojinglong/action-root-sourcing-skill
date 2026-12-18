# 国家/地区索引：数据来源、修改与许可

`country-regions.tsv` 是覆盖台账用的国家/地区索引（249 条 ISO 3166-1 国家/地区/属地记录，含南极洲这一特殊地区），不是文化事实库，不用于判断政治地位。生成日期：2026-12-16。

## 来源

1. **英文名称、ISO 3166-1 代码、UN M49 region / sub-region / intermediate-region**
   - 仓库：[lukes/ISO-3166-Countries-with-Regional-Codes](https://github.com/lukes/ISO-3166-Countries-with-Regional-Codes)
   - 文件：[all/all.csv](https://raw.githubusercontent.com/lukes/ISO-3166-Countries-with-Regional-Codes/master/all/all.csv)
   - 取用提交：`145f1ad3caff212ed25f42b0ee2c8b92a75af895`（提交日期 2024-06-29）
   - 许可：[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
   - 取用日期：2026-12-16；原始下载文件 SHA-256：`347bba35029f804f53780062052499781d267b8a5d887bf3b051e80a68390d6d`

2. **中文名称**
   - 仓库：[umpirsky/country-list](https://github.com/umpirsky/country-list)
   - 文件：[data/zh_CN/country.csv](https://raw.githubusercontent.com/umpirsky/country-list/master/data/zh_CN/country.csv)
   - 取用提交：`bd490a163ae4709bbe4b54c4f638f24e032828d2`（提交日期 2026-04-17）
   - 许可：[MIT](https://github.com/umpirsky/country-list/blob/master/LICENSE)
   - 取用日期：2026-12-16；原始下载文件 SHA-256：`47f4ab9f23e5f64aa2d6fe3c8178f3644bced03daef00e978317a3f1a444f075`

## 对来源的修改

- 只保留 `iso2 / iso3 / name_zh / name_en / un_region / coverage_region / un_subregion / un_intermediate_region / note` 字段；没有加入人口、宗教、语言、法律、经济或文化标签。
- `coverage_region` 是本 skill 的覆盖分组，不是 UN 官方字段。映射为：Africa→非洲、Asia→亚洲、Europe→欧洲、Oceania→大洋洲；Americas 的 Northern America 子区→北美，其余 Americas→拉丁美洲和加勒比。
- 按覆盖用途分组并按英文名称排序；增加 `note` 说明特殊行。
- `TW` 在来源中的 region / sub-region 为空：本索引仅将其 `coverage_region` 归为亚洲，`un_region / un_subregion` 保留为空；不据此作政治地位判断。
- `AQ`（南极洲）作为特殊地区保留，`coverage_region` 为南极洲；无常住人口，相关行动只限科研/访问站点等合法活动。
- 中文名称沿用来源；不同地区对同一国家/地区的称呼可能不同，涉及本地沟通时仍需核验。

## 许可

- 本索引中的英文名称、ISO 代码及 UN M49 字段改编自来源 1；按 CC BY-SA 4.0，包含这些改编字段的 `country-regions.tsv` 以 CC BY-SA 4.0 提供。再分发时应保留作者/来源署名、许可链接，并注明修改。
- 中文名称字段来自来源 2，按 MIT 保留以下版权和许可声明；MIT 声明仅适用于该中文名称字段及其原始数据，不改变来源 1 字段的 CC BY-SA 义务。

```text
Copyright (c) Saša Stamenković <umpirsky@gmail.com>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is furnished
to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.
```
