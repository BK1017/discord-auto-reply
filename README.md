# Discord 自動回覆機器人

這是一個基於 Python 的 Discord Bot，可以根據 JSON 設定檔自動回覆訊息。

## 功能
- 偵測公開頻道訊息中的關鍵字
- 根據 `replies.json` 的設定回覆訊息
- 使用 `.env` 管理 Discord Bot Token（安全性）

## 安裝
1. 複製專案
   ```bash
   git clone https://github.com/BK1017/discord-bot.git
   cd discord-bot

2. 安裝套件
    ```bash
    pip install -r requirements.txt

3. 建立 .env 檔案
    ```ini
    DISCORD_TOKEN=你的Discord Bot Token

4. 啟動機器人
    ```bash
    python bot.py

5. 部署與運行方式
**GitHub 只是存放程式碼**，不會幫你運行機器人。  
你有幾個選擇：

1. **本地運行**：自己在電腦上 `python bot.py`，但關掉電腦就停了。  
2. **雲端部署**：  
   - **Railway.app**（免費，適合 Discord Bot）  
   - **Heroku**（免費額度少，常用）  
   - **VPS / 雲伺服器**（Linode, DigitalOcean, AWS, GCP, Azure）  

    在雲端部署時，Token 不能用 `.env` 上傳，而是放在 **平台的環境變數設定**。  