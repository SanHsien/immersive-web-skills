# 安全政策

## 支援範圍

安全修正以本 fork 的最新 `main` 為主；產品技能本身的問題也會視需要回報原作者。

## 私下回報

若發現針對本 fork 維護骨架或相關工具的安全漏洞，請使用 GitHub Security Advisories 的 **Report a vulnerability** 私下回報：
<https://github.com/SanHsien/immersive-web-skills/security/advisories/new>。
請勿先建立公開 Issue，也不要附上任何真實 API key、token 或個人憑證。

若問題屬於上游技能內容，亦可向原作者 Kevin Tsai（[`kevintsai1202/immersive-web-skills`](https://github.com/kevintsai1202/immersive-web-skills)）通報。

## 特別注意

- **本技能包本身無本機執行腳本**：`skills/immersive-web-storytelling/` 僅包含 Markdown 指示與參考文件（無 Python／Node／Shell 執行檔）。
- **前置依賴安裝指令**：上游文件提醒使用者執行 `npx skills add greensock/gsap-skills`。執行第三方套件安裝前應自行確認來源與版本。
- **生成網頁的外部資源**：技能指引的實作模式涉及第三方 CDN（GSAP、Lenis、Cloudflare R2）與 Web Audio／影片串流載入。部署正式網站時建議設定 Content Security Policy（CSP）、固定 CDN 版本／SRI，並留意外部資源的隱私與可用性。
