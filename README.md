# 搬搬熊快速搬家｜一頁式網站

純靜態網站（HTML + CSS + 少量 JS），不需要建置工具，可以直接部署到 GitHub Pages。

## 檔案結構

```
index.html            網頁本體（樣式、內容、程式都在這一個檔案）
site.webmanifest      手機「加到主畫面」設定
favicon.ico           瀏覽器分頁小圖示
.nojekyll             讓 GitHub Pages 不經 Jekyll 處理
assets/
  og.jpg              分享縮圖 1200×630
  icons/              favicon、apple-touch-icon、PWA 圖示
  img/                全部插圖（WebP）與 Logo 熊頭
```

## 部署到 GitHub Pages

1. 在 GitHub 建立新的 repository（例如 `banbanbear`），設為 Public。
2. 把這個資料夾裡的**所有檔案**（包含隱藏檔 `.nojekyll`）上傳到 repo 根目錄。
   - 網頁上傳：repo 頁面 → Add file → Upload files，把檔案拖進去 → Commit。
   - 或用指令：
     ```bash
     git init && git add . && git commit -m "first deploy"
     git branch -M main
     git remote add origin https://github.com/<帳號>/<repo>.git
     git push -u origin main
     ```
3. repo → Settings → Pages → Source 選 **Deploy from a branch**，Branch 選 `main`、資料夾選 `/ (root)` → Save。
4. 約 1–2 分鐘後，網站會出現在 `https://<帳號>.github.io/<repo>/`。

## 上線前要改的設定

| 位置 | 要改什麼 |
| --- | --- |
| `index.html` 裡所有 `SITE_URL` | 換成正式網址，結尾要有 `/`（例：`https://帳號.github.io/banbanbear/`），分享縮圖才會顯示 |
| `index.html` 最下方 `CONFIG.lineId` | LINE 官方帳號 ID（例：`@banbanbear`），填了之後按鈕會直接開啟 LINE 並帶入預填訊息 |
| `CONFIG.phone` | 客戶確認後的電話號碼（全站電話會一起更新） |
| `CONFIG.lineQr` | LINE QR Code 圖檔路徑；把圖放進 `assets/img/` 後填入，桌機版才會顯示 |
| `<head>` 的 GA4 區塊 | 有 GA4 評估 ID 時取消註解；LINE / 電話按鈕點擊已預先埋好事件 `click_line`、`click_phone` |
| JSON-LD 的 `telephone` | 電話確認後同步修改 |

## 自訂網域（選用）

repo → Settings → Pages → Custom domain 填入網域，並在網域商設定 CNAME 指向 `<帳號>.github.io`。改完記得把 `SITE_URL` 換成新網域。
