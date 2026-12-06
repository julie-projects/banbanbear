# 搬搬熊快速搬家｜一頁式網站

- 正式網址：https://banbanbear-5f84c.web.app/
- 部署方式：推送（push）到 `main` 分支後，GitHub Actions 會自動部署到 Firebase Hosting（專案 `banbanbear-5f84c`）。
- 修改紀錄：repo 的 Commits 頁面；部署紀錄：Actions 頁面。

## 檔案結構

```
public/                 網站本體（Firebase 只會發布這個資料夾）
  index.html            樣式、內容、程式都在這個檔案
  site.webmanifest      手機「加到主畫面」設定
  favicon.ico
  assets/og.jpg         分享縮圖 1200×630
  assets/icons/         favicon、apple-touch-icon、PWA 圖示
  assets/img/           全部插圖（WebP）與 Logo 熊頭
firebase.json           Hosting 設定（圖片快取 30 天、HTML 快取 5 分鐘）
.github/workflows/      自動部署設定
```

## 常改的設定（public/index.html 最下方 CONFIG）

| 項目 | 說明 |
| --- | --- |
| `lineId` | LINE 官方帳號 ID（例：`@banbanbear`），填了按鈕才會直接開啟 LINE |
| `phone` | 電話（全站一起更新；JSON-LD 的 telephone 也要同步） |
| `lineQr` | LINE QR Code 圖檔路徑，放進 `public/assets/img/` 後填入 |

## 怎麼修改

- **網頁上改**：在 GitHub 打開檔案 → 鉛筆圖示編輯 → Commit changes，約 1 分鐘後網站自動更新。
- **電腦上改**：`git pull` → 修改 → `git commit` → `git push`。
- **緊急手動部署**：`npx firebase-tools deploy --only hosting`
