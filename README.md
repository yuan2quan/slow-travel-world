# 慢游世界 · 和妈妈一起旅行

**[主页访问 →](https://yuan2quan.github.io/slow-travel-world/)**

[GitHub 仓库](https://github.com/yuan2quan/slow-travel-world) · [慢游中国](https://github.com/yuan2quan/slow-travel-china)

一份可以慢慢实现的旅行画册：十二次正式计划（含国内古都与欧洲三国）、六次远方心愿，以及页面底部的互动目的地地图。

## 本地查看

直接打开 `index.html`，或执行：

```sh
python3 -m http.server 8000
```

访问 http://localhost:8000 。页面无需安装依赖或配置密钥。

## 文件结构

- `index.html`：可直接部署的网站入口，内嵌脚本、旅行数据与地图。
- `src/index.template.html`：维护用 HTML/CSS/JavaScript 源码。
- `data/trips.json`：十次旅行的日期、天数、主题、挑战度和行程建议。
- `data/wishes.json`：美国、土耳其、俄罗斯、埃及、印度及东非 Safari，暂不排期。
- `data/world.svg`：目的地地图底图。
- `scripts/build.py`：将源码与数据组合成网站入口。
- `design/concept.png`：视觉设计参考。
- `assets/`：页面使用的 19 张图片，随网站一同部署。
- `data/image-sources.json`：图片原始链接与本地文件对照。
- `.nojekyll`：GitHub Pages 静态文件标记。

## 修改与更新

修改 `data/trips.json` 中的旅行信息，或 `src/index.template.html` 中的样式和交互。远方心愿维护在 `data/wishes.json`，地图附加地点定义在模板内。运行：

```sh
python3 scripts/build.py
```

将更新后的源文件、资源和 `index.html` 一起提交并推送至 `main`，GitHub Pages 会自动发布。

## 内容与资源

年份、假期、天数及目的地来自个人旅行计划；路线为初步建议。地图坐标采用代表地点，不代表交通路线。地图底图为 Natural Earth 地理数据。

照片已保存到 `assets/` 随网站部署，来自 Unsplash、Civitatis、kimkim、Borneo Eco Tours 和 U.S. Commercial Service；来源链接见网页底部。原始图片链接保存在 `data/image-sources.json`，原作者的权利与许可仍适用。设计参考为 AI 生成概念图。

## 已检查

桌面 1440×1000 与手机 390×844；旅行详情展开、区域切换、地图选中与旅行跳转；手机无横向溢出。

## 已确定的排期

| 年份 | 春节 | 五一 | 国庆 |
|---|---|---|---|
|2027|北京＋西安＋洛阳|—|韩国|
|2028|德国＋法国＋意大利|—|日本|
|2029|泰国|—|新加坡＋西马|
|2030|—|婆罗洲＋文莱（五一搭配年假，5月上旬）|巴厘岛|
|2031|柬埔寨＋老挝|—|哈萨克斯坦＋乌兹别克斯坦|
|2032|阿联酋＋卡塔尔|—|越南|

新增国内与欧洲旅行天数待定，其余天数沿用原计划。
