"""Password-protected temporary file transfer, for a single user."""
import re
import time
from pathlib import Path

import streamlit as st

st.set_page_config(page_title='臨時檔案傳輸', page_icon='📦')
MAX_MB = 100
TTL_HOURS = 24
ROOT = Path(__file__).resolve().parent
STORE = ROOT / 'temporary_files'
STORE.mkdir(exist_ok=True)


def clean_expired():
    cutoff = time.time() - TTL_HOURS * 3600
    for file in STORE.iterdir():
        if file.is_file() and not file.is_symlink() and file.stat().st_mtime < cutoff:
            file.unlink(missing_ok=True)


def safe_name(name):
    name = name.replace('\\', '/').split('/')[-1]
    name = re.sub(r'[^\w.()\- ]', '_', name).strip(' .')
    return name[:140] or 'file'


def new_path(name):
    target = STORE / name
    if not target.exists():
        return target
    p = Path(name)
    for n in range(1, 10000):
        target = STORE / f'{p.stem}_{n}{p.suffix}'
        if not target.exists():
            return target
    raise RuntimeError('Too many files with the same name')


st.title('📦 臨時檔案傳輸')
st.caption('每個檔案最多 100 MB，檔案在上傳 24 小時後清理（下次有人開啟頁面時執行）。')
clean_expired()
with st.form('upload', clear_on_submit=True):
    files = st.file_uploader('選擇檔案', accept_multiple_files=True)
    submitted = st.form_submit_button('⬆️ 上傳', type='primary')
if submitted:
    if not files:
        st.warning('請先選擇檔案。')
    for file in files:
        if file.size == 0 or file.size > MAX_MB * 1024 * 1024:
            st.warning(f'{file.name}：檔案必須大於 0 且不超過 {MAX_MB} MB。')
            continue
        target = new_path(safe_name(file.name))
        with target.open('wb') as out:
            while chunk := file.read(1024 * 1024):
                out.write(chunk)
        st.success(f'已上傳：{target.name}')

st.divider()
st.subheader('📥 下載檔案')
items = sorted((p for p in STORE.iterdir() if p.is_file() and not p.is_symlink()), key=lambda p: p.stat().st_mtime, reverse=True)
if not items:
    st.info('目前沒有檔案。')
for item in items:
    with st.container(border=True):
        st.write(f'**{item.name}** ({item.stat().st_size / 1024 / 1024:.2f} MB)')
        with item.open('rb') as f:
            st.download_button('⬇️ 下載', f, file_name=item.name, mime='application/octet-stream', key=f'd_{item.name}')
        if st.button('刪除', key=f'r_{item.name}'):
            item.unlink(missing_ok=True)
            st.rerun()

st.warning('此網站沒有密碼保護。任何知道網址的人都可以上傳、下載和刪除檔案，請勿存放敏感資料。')
st.caption('檔案只暫存在執行網站的主機，不會出現在 GitHub Repository；雲端重啟可能提前清除檔案。')
