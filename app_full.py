# app_full.py：完整示範版（前台＋後台都看得到）
# 內容和 app.py 完全一樣，只是一打開就顯示「後台」，給自己上台示範用。
# 部署時另外建一個網站，Main file path 填 app_full.py；給評審、同學的網站仍然用 app.py（只有前台）。
# 要改畫面或計算，請改 app.py，兩個網站會一起更新。

import os
import runpy
import streamlit as st

st.session_state["full_version"] = True
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py"), run_name="__main__")