# 無密碼臨時檔案傳輸工具（100 MB）

使用 Streamlit 製作簡單網頁，可上傳、下載、刪除檔案。每檔上限 100 MB。

## 本機執行

需要 Python 3.10+：

```powershell
pip install -r requirements.txt
streamlit run app.py
```

## 放到 GitHub 並部署網站

1. 把 `app.py`、`requirements.txt`、`README.md`、`.gitignore`、`.streamlit/config.toml` 放進 GitHub Repository。
2. 到 [Streamlit Community Cloud](https://share.streamlit.io/) 連接 GitHub Repository，選擇 `app.py` 部署。
3. 開啟部署網址即可使用，不需要登入密碼。

## 檔案會出現在 GitHub 嗎？

**不會。** GitHub 只存放程式碼。上傳檔案暫存在執行 Streamlit 的主機 `temporary_files/` 目錄；該目錄被 `.gitignore` 排除，且程式不會把檔案提交到 GitHub。要下載檔案，請回到 Streamlit 網站。

## 注意事項

- 沒有密碼保護，任何知道網站網址的人都能上傳、下載和刪除檔案；請勿上傳機密資料。
- 檔案上傳 24 小時後，在下一次頁面執行時清理。
- 雲端主機的本機磁碟可能隨重啟、休眠或重新部署而清空，因此不保證保留 24 小時。
- 多檔、大檔操作仍受部署平台的記憶體及磁碟限制。
