# import streamlit as st
# from preprocessor import preprocess
# import helper
# import matplotlib.pyplot as plt
# import seaborn as sns
#
# st.sidebar.title('WhatsApp Chat Analyzer')
#
# uploaded_file = st.sidebar.file_uploader("Choose a file")
# if uploaded_file is not None:
#     bytes_data = uploaded_file.getvalue()
#     data = bytes_data.decode("utf-8")
#
#     df = preprocess(data)
#     # st.dataframe(df)
#
#     # fetch unique users
#     user_list = df['user'].unique().tolist()
#     if 'group_notification' in user_list:
#         user_list.remove('group_notification')
#     user_list.sort()
#     user_list.insert(0, "Overall")
#
#     selected_user = st.sidebar.selectbox("Show analysis wrt", user_list)
#
#     if st.sidebar.button("Show Analysis"):
#
#         # ===== Stats Area =====
#         num_messages, words, num_media_messages, num_links = helper.fetch_stats(selected_user, df)
#         st.title("Top Statistics")
#         col1, col2, col3, col4 = st.columns(4)
#
#         with col1:
#             st.header("Total Messages")
#             st.title(num_messages)
#         with col2:
#             st.header("Total Words")
#             st.title(words)
#         with col3:
#             st.header("Media Shared")
#             st.title(num_media_messages)
#         with col4:
#             st.header("Links Shared")
#             st.title(num_links)
#
#         # ===== Timeline =====
#         st.title("Monthly Timeline")
#         timeline = helper.monthly_timeline(selected_user, df)
#         fig, ax = plt.subplots()
#         ax.plot(timeline['time'], timeline['message'], color='green')
#         plt.xticks(rotation='vertical')
#         st.pyplot(fig)
#
#         # st.title("Daily Timeline")
#         # daily_timeline = helper.daily_timeline(selected_user, df)
#         # fig, ax = plt.subplots()
#         # ax.plot(daily_timeline['only_date'], daily_timeline['message'], color='black')
#         # plt.xticks(rotation='vertical')
#         # st.pyplot(fig)
#
#         # ===== Activity Map =====
#         st.title('Activity Map')
#         col1, col2 = st.columns(2)
#
#         with col1:
#             st.header("Most busy day")
#             busy_day = helper.week_activity_map(selected_user, df)
#             fig, ax = plt.subplots()
#             ax.bar(busy_day.index, busy_day.values, color='purple')
#             plt.xticks(rotation='vertical')
#             st.pyplot(fig)
#
#         with col2:
#             st.header("Most busy month")
#             busy_month = helper.month_activity_map(selected_user, df)
#             fig, ax = plt.subplots()
#             ax.bar(busy_month.index, busy_month.values, color='orange')
#             plt.xticks(rotation='vertical')
#             st.pyplot(fig)
#
#         st.title("Weekly Activity Map")
#         user_heatmap = helper.activity_heatmap(selected_user, df)
#         fig, ax = plt.subplots()
#         sns.heatmap(user_heatmap, ax=ax)
#         st.pyplot(fig)
#
#         # ===== Most Busy Users =====
#         if selected_user == 'Overall':
#             st.title('Most Busy Users')
#             x, new_df = helper.most_busy_users(df)
#             fig, ax = plt.subplots()
#             col1, col2 = st.columns(2)
#             with col1:
#                 ax.bar(x.index, x.values, color='red')
#                 plt.xticks(rotation='vertical')
#                 st.pyplot(fig)
#             with col2:
#                 st.dataframe(new_df)
#
#         # ===== WordCloud =====
#         st.title("Wordcloud")
#         df_wc = helper.create_wordcloud(selected_user, df)
#         fig, ax = plt.subplots()
#         ax.imshow(df_wc)
#         ax.axis('off')  # remove axes
#         st.pyplot(fig)
#
#         # ===== Most Common Words =====
#         most_common_df = helper.most_common_words(selected_user, df)
#
#         fig, ax = plt.subplots()
#         ax.barh(most_common_df['word'], most_common_df['count'], color='skyblue')
#         plt.xticks(rotation='vertical')
#         st.title('Most common words')
#         st.pyplot(fig)
#
#         # ===== Emoji Analysis =====
#         emoji_df = helper.emoji_helper(selected_user, df)
#         st.title("Emoji Analysis")
#         col1, col2 = st.columns(2)
#
#         with col1:
#             st.dataframe(emoji_df)
#
#         with col2:
#             fig, ax = plt.subplots()
#             plt.rcParams['font.family'] = 'Segoe UI Emoji'  # Windows font for emojis
#             top_emoji = emoji_df.head(5)
#             ax.pie(
#                 top_emoji['count'],
#                 labels=top_emoji['emoji'],
#                 autopct="%0.2f"
#             )
#             st.pyplot(fig)






# import streamlit as st
# from preprocessor import preprocess
# import helper
# import matplotlib.pyplot as plt
# import seaborn as sns
#
# # ================= PAGE CONFIG =================
# st.set_page_config(
#     page_title="WhatsApp Chat Analyzer 🚀",
#     page_icon="💬",
#     layout="wide"
# )
#
# # ================= ADVANCED CSS =================
# st.markdown("""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;500;700&display=swap');
#
# html, body, [class*="css"] {
#     font-family: 'Poppins', sans-serif;
# }
#
# .main {
#     background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
# }
#
# h1 {
#     font-size: 48px;
#     background: linear-gradient(90deg, #25D366, #00ffcc);
#     -webkit-background-clip: text;
#     -webkit-text-fill-color: transparent;
# }
#
# h2, h3, h4 {
#     color: #00ffcc;
# }
#
# .glass {
#     background: rgba(255, 255, 255, 0.08);
#     border-radius: 16px;
#     padding: 20px;
#     backdrop-filter: blur(10px);
#     box-shadow: 0 8px 32px rgba(0,0,0,0.4);
# }
#
# .stat {
#     text-align: center;
#     padding: 25px;
#     border-radius: 20px;
#     background: linear-gradient(135deg, #25D366, #128C7E);
#     color: black;
#     box-shadow: 0 10px 25px rgba(0,0,0,0.4);
# }
#
# .stat h2 {
#     font-size: 20px;
# }
#
# .stat p {
#     font-size: 34px;
#     font-weight: bold;
# }
#
# .section-title {
#     margin-top: 50px;
#     font-size: 30px;
# }
#
# .sidebar .sidebar-content {
#     background: linear-gradient(180deg, #141E30, #243B55);
# }
# </style>
# """, unsafe_allow_html=True)
#
# # ================= SIDEBAR =================
# st.sidebar.markdown("## 💬 WhatsApp Chat Analyzer")
# st.sidebar.markdown("✨ **Smart • Colorful • Powerful**")
# st.sidebar.markdown("---")
#
# uploaded_file = st.sidebar.file_uploader("📂 Upload WhatsApp Chat (.txt)")
#
# if uploaded_file is not None:
#     data = uploaded_file.getvalue().decode("utf-8")
#     df = preprocess(data)
#
#     user_list = df['user'].unique().tolist()
#     if 'group_notification' in user_list:
#         user_list.remove('group_notification')
#     user_list.sort()
#     user_list.insert(0, "Overall")
#
#     selected_user = st.sidebar.selectbox("👤 Select Chat", user_list)
#
#     if st.sidebar.button("🚀 Analyze Chat", use_container_width=True):
#
#         # ================= HEADER =================
#         st.markdown("# 💬 WhatsApp Chat Analyzer")
#         st.markdown(f"### 📊 Analysis for **{selected_user}**")
#         st.markdown("---")
#
#         # ================= STATS =================
#         num_messages, words, num_media_messages, num_links = helper.fetch_stats(selected_user, df)
#
#         col1, col2, col3, col4 = st.columns(4)
#         with col1:
#             st.markdown(f"<div class='stat'>💬<h2>Messages</h2><p>{num_messages}</p></div>", unsafe_allow_html=True)
#         with col2:
#             st.markdown(f"<div class='stat'>📝<h2>Words</h2><p>{words}</p></div>", unsafe_allow_html=True)
#         with col3:
#             st.markdown(f"<div class='stat'>📸<h2>Media</h2><p>{num_media_messages}</p></div>", unsafe_allow_html=True)
#         with col4:
#             st.markdown(f"<div class='stat'>🔗<h2>Links</h2><p>{num_links}</p></div>", unsafe_allow_html=True)
#
#         # ================= TIMELINE =================
#         st.markdown("<div class='section-title'>📅 Monthly Timeline</div>", unsafe_allow_html=True)
#         st.markdown("<div class='glass'>", unsafe_allow_html=True)
#
#         timeline = helper.monthly_timeline(selected_user, df)
#         fig, ax = plt.subplots(figsize=(10,4))
#         ax.plot(timeline['time'], timeline['message'], marker='o')
#         plt.xticks(rotation=45)
#         st.pyplot(fig)
#         st.markdown("</div>", unsafe_allow_html=True)
#
#         # ================= ACTIVITY =================
#         st.markdown("<div class='section-title'>🔥 Activity Insights</div>", unsafe_allow_html=True)
#         col1, col2 = st.columns(2)
#
#         with col1:
#             st.markdown("<div class='glass'>📆 **Busy Days**</div>", unsafe_allow_html=True)
#             busy_day = helper.week_activity_map(selected_user, df)
#             fig, ax = plt.subplots()
#             ax.bar(busy_day.index, busy_day.values)
#             st.pyplot(fig)
#
#         with col2:
#             st.markdown("<div class='glass'>🗓 **Busy Months**</div>", unsafe_allow_html=True)
#             busy_month = helper.month_activity_map(selected_user, df)
#             fig, ax = plt.subplots()
#             ax.bar(busy_month.index, busy_month.values)
#             st.pyplot(fig)
#
#         # ================= HEATMAP =================
#         st.markdown("<div class='section-title'>🌡 Weekly Heatmap</div>", unsafe_allow_html=True)
#         fig, ax = plt.subplots(figsize=(10,4))
#         sns.heatmap(helper.activity_heatmap(selected_user, df), cmap="coolwarm", ax=ax)
#         st.pyplot(fig)
#
#         # ================= BUSY USERS =================
#         if selected_user == "Overall":
#             st.markdown("<div class='section-title'>👥 Most Active Users</div>", unsafe_allow_html=True)
#             x, new_df = helper.most_busy_users(df)
#             col1, col2 = st.columns(2)
#
#             with col1:
#                 fig, ax = plt.subplots()
#                 ax.bar(x.index, x.values)
#                 plt.xticks(rotation=45)
#                 st.pyplot(fig)
#
#             with col2:
#                 st.dataframe(new_df, use_container_width=True)
#
#         # ================= WORD CLOUD =================
#         st.markdown("<div class='section-title'>☁️ Word Cloud Magic</div>", unsafe_allow_html=True)
#         fig, ax = plt.subplots()
#         ax.imshow(helper.create_wordcloud(selected_user, df))
#         ax.axis("off")
#         st.pyplot(fig)
#
#         # ================= COMMON WORDS =================
#         st.markdown("<div class='section-title'>📝 Most Used Words</div>", unsafe_allow_html=True)
#         common_df = helper.most_common_words(selected_user, df)
#         fig, ax = plt.subplots()
#         ax.barh(common_df['word'], common_df['count'])
#         st.pyplot(fig)
#
#         # ================= EMOJIS =================
#         st.markdown("<div class='section-title'>😄 Emoji Vibes</div>", unsafe_allow_html=True)
#         emoji_df = helper.emoji_helper(selected_user, df)
#
#         col1, col2 = st.columns(2)
#         with col1:
#             st.dataframe(emoji_df, use_container_width=True)
#
#         with col2:
#             plt.rcParams['font.family'] = 'Segoe UI Emoji'
#             top_emoji = emoji_df.head(5)
#             fig, ax = plt.subplots()
#             ax.pie(top_emoji['count'], labels=top_emoji['emoji'], autopct="%0.1f%%")
#             st.pyplot(fig)








# import streamlit as st
# from preprocessor import preprocess
# import helper
# import matplotlib.pyplot as plt
# import seaborn as sns
# from fpdf import FPDF
#
# # =====================================================
# # PAGE CONFIG
# # =====================================================
# st.set_page_config(
#     page_title="WhatsApp Chat Analyzer",
#     page_icon="💬",
#     layout="wide",
#     initial_sidebar_state="collapsed"
# )
#
# # =====================================================
# # SESSION STATE
# # =====================================================
# if "theme" not in st.session_state:
#     st.session_state.theme = "dark"
#
# # =====================================================
# # THEME COLORS
# # =====================================================
# if st.session_state.theme == "dark":
#     BG = "#0f172a"
#     CARD = "#111827"
#     TEXT = "#e5e7eb"
#     ACCENT = "#25D366"
# else:
#     BG = "#f9fafb"
#     CARD = "#ffffff"
#     TEXT = "#111827"
#     ACCENT = "#16a34a"
#
# # =====================================================
# # CSS
# # =====================================================
# st.markdown(f"""
# <style>
# html, body {{
#     background-color: {BG};
#     color: {TEXT};
# }}
#
# header {{visibility: hidden;}}
#
# .main-title {{
#     display:flex;
#     align-items:center;
#     gap:15px;
#     font-size:42px;
#     font-weight:700;
# }}
#
# .card {{
#     background:{CARD};
#     border-radius:16px;
#     padding:20px;
#     box-shadow:0 10px 30px rgba(0,0,0,0.35);
#     animation: fadeUp 0.6s ease;
# }}
#
# .stat {{
#     text-align:center;
#     border-radius:18px;
#     padding:22px;
#     background:linear-gradient(135deg, #25D366, #128C7E);
#     color:black;
# }}
#
# .section {{
#     font-size:28px;
#     font-weight:600;
#     margin:40px 0 20px;
#     animation: slideIn 0.6s ease;
# }}
#
# @keyframes fadeUp {{
#     from {{opacity:0; transform:translateY(30px)}}
#     to {{opacity:1; transform:translateY(0)}}
# }}
#
# @keyframes slideIn {{
#     from {{opacity:0; transform:translateX(-30px)}}
#     to {{opacity:1; transform:translateX(0)}}
# }}
#
# @media(max-width:768px) {{
#     .main-title {{
#         font-size:30px;
#         flex-direction:column;
#     }}
# }}
# </style>
# """, unsafe_allow_html=True)
#
# # =====================================================
# # HEADER
# # =====================================================
# col1, col2, col3 = st.columns([6,2,2])
#
# with col1:
#     st.markdown(f"""
#     <div class="main-title">
#         <img src="https://upload.wikimedia.org/wikipedia/commons/6/6b/WhatsApp.svg" width="55">
#         WhatsApp Chat Analyzer
#     </div>
#     """, unsafe_allow_html=True)
#
# with col2:
#     if st.button("🌙 / ☀ Theme"):
#         st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"
#         st.rerun()
#
# with col3:
#     export_pdf = st.button("📄 Export PDF")
#
# st.markdown("---")
#
# # =====================================================
# # FILE UPLOAD (MAIN SCREEN – NO SIDEBAR DEPENDENCY)
# # =====================================================
# uploaded_file = st.file_uploader("📂 Upload WhatsApp Chat (.txt)", type=["txt"])
#
# if uploaded_file:
#     data = uploaded_file.getvalue().decode("utf-8")
#     df = preprocess(data)
#
#     users = df["user"].unique().tolist()
#     if "group_notification" in users:
#         users.remove("group_notification")
#     users.sort()
#     users.insert(0, "Overall")
#
#     selected_user = st.selectbox("👤 Select User", users)
#
#     if st.button("🚀 Analyze Chat", use_container_width=True):
#
#         # =====================================================
#         # STATS
#         # =====================================================
#         st.markdown('<div class="section">📊 Chat Overview</div>', unsafe_allow_html=True)
#
#         num_messages, words, media, links = helper.fetch_stats(selected_user, df)
#
#         c1, c2, c3, c4 = st.columns(4)
#         c1.markdown(f"<div class='stat'>💬<h4>Messages</h4><h2>{num_messages}</h2></div>", unsafe_allow_html=True)
#         c2.markdown(f"<div class='stat'>📝<h4>Words</h4><h2>{words}</h2></div>", unsafe_allow_html=True)
#         c3.markdown(f"<div class='stat'>📸<h4>Media</h4><h2>{media}</h2></div>", unsafe_allow_html=True)
#         c4.markdown(f"<div class='stat'>🔗<h4>Links</h4><h2>{links}</h2></div>", unsafe_allow_html=True)
#
#         # =====================================================
#         # TIMELINE
#         # =====================================================
#         st.markdown('<div class="section">📅 Monthly Timeline</div>', unsafe_allow_html=True)
#         timeline = helper.monthly_timeline(selected_user, df)
#         fig, ax = plt.subplots(figsize=(10,4))
#         ax.plot(timeline["time"], timeline["message"], marker="o")
#         plt.xticks(rotation=45)
#         st.pyplot(fig)
#
#         # =====================================================
#         # ACTIVITY
#         # =====================================================
#         st.markdown('<div class="section">🔥 Activity Insights</div>', unsafe_allow_html=True)
#         col1, col2 = st.columns(2)
#
#         with col1:
#             day = helper.week_activity_map(selected_user, df)
#             fig, ax = plt.subplots()
#             ax.bar(day.index, day.values)
#             st.pyplot(fig)
#
#         with col2:
#             month = helper.month_activity_map(selected_user, df)
#             fig, ax = plt.subplots()
#             ax.bar(month.index, month.values)
#             st.pyplot(fig)
#
#         # =====================================================
#         # HEATMAP
#         # =====================================================
#         st.markdown('<div class="section">🌡 Weekly Heatmap</div>', unsafe_allow_html=True)
#         fig, ax = plt.subplots(figsize=(10,4))
#         sns.heatmap(helper.activity_heatmap(selected_user, df), ax=ax)
#         st.pyplot(fig)
#
#         # =====================================================
#         # BUSY USERS
#         # =====================================================
#         if selected_user == "Overall":
#             st.markdown('<div class="section">👥 Most Active Users</div>', unsafe_allow_html=True)
#             x, new_df = helper.most_busy_users(df)
#             col1, col2 = st.columns(2)
#
#             with col1:
#                 fig, ax = plt.subplots()
#                 ax.bar(x.index, x.values)
#                 plt.xticks(rotation=45)
#                 st.pyplot(fig)
#
#             with col2:
#                 st.dataframe(new_df)
#
#         # =====================================================
#         # WORD CLOUD
#         # =====================================================
#         st.markdown('<div class="section">☁️ Word Cloud</div>', unsafe_allow_html=True)
#         fig, ax = plt.subplots()
#         ax.imshow(helper.create_wordcloud(selected_user, df))
#         ax.axis("off")
#         st.pyplot(fig)
#
#         # =====================================================
#         # COMMON WORDS
#         # =====================================================
#         st.markdown('<div class="section">📝 Most Used Words</div>', unsafe_allow_html=True)
#         common = helper.most_common_words(selected_user, df)
#         fig, ax = plt.subplots()
#         ax.barh(common["word"], common["count"])
#         st.pyplot(fig)
#
#         # =====================================================
#         # EMOJIS
#         # =====================================================
#         st.markdown('<div class="section">😄 Emoji Analysis</div>', unsafe_allow_html=True)
#         emoji_df = helper.emoji_helper(selected_user, df)
#
#         col1, col2 = st.columns(2)
#         col1.dataframe(emoji_df)
#
#         top = emoji_df.head(5)
#         fig, ax = plt.subplots()
#         ax.pie(top["count"], labels=top["emoji"], autopct="%0.1f%%")
#         col2.pyplot(fig)
#
#         # =====================================================
#         # PDF EXPORT
#         # =====================================================
#         if export_pdf:
#             pdf = FPDF()
#             pdf.add_page()
#             pdf.set_font("Arial", size=12)
#             pdf.cell(0, 10, f"WhatsApp Chat Analysis - {selected_user}", ln=True)
#             pdf.cell(0, 10, f"Messages: {num_messages}", ln=True)
#             pdf.cell(0, 10, f"Words: {words}", ln=True)
#             pdf.cell(0, 10, f"Media: {media}", ln=True)
#             pdf.cell(0, 10, f"Links: {links}", ln=True)
#             pdf.output("chat_report.pdf")
#             st.success("✅ PDF Exported: chat_report.pdf")







# import streamlit as st
# from preprocessor import preprocess
# import helper
# import matplotlib.pyplot as plt
# import seaborn as sns
# from fpdf import FPDF
# import tempfile
# import os
#
# # =====================================================
# # PAGE CONFIG
# # =====================================================
# st.set_page_config(
#     page_title="WhatsApp Chat Analyzer",
#     page_icon="💬",
#     layout="wide",
#     initial_sidebar_state="collapsed"
# )
#
# # =====================================================
# # SESSION STATE
# # =====================================================
# if "dark_mode" not in st.session_state:
#     st.session_state.dark_mode = True
#
# if "export_pdf" not in st.session_state:
#     st.session_state.export_pdf = False
#
# # =====================================================
# # THEME COLORS
# # =====================================================
# if st.session_state.dark_mode:
#     BG = "#0f172a"
#     CARD = "#111827"
#     TEXT = "#e5e7eb"
# else:
#     BG = "#f9fafb"
#     CARD = "#ffffff"
#     TEXT = "#111827"
#
# # =====================================================
# # CSS
# # =====================================================
# st.markdown(f"""
# <style>
# html, body {{
#     background-color: {BG};
#     color: {TEXT};
# }}
#
# header {{visibility: hidden;}}
#
# .card {{
#     background:{CARD};
#     padding:20px;
#     border-radius:18px;
#     box-shadow:0 10px 25px rgba(0,0,0,0.35);
#     margin-bottom:20px;
# }}
#
# .section {{
#     font-size:28px;
#     font-weight:600;
#     margin:40px 0 20px;
# }}
#
# .stat {{
#     text-align:center;
#     border-radius:18px;
#     padding:22px;
#     background:linear-gradient(135deg, #25D366, #128C7E);
#     color:black;
# }}
# </style>
# """, unsafe_allow_html=True)
#
# # =====================================================
# # HEADER
# # =====================================================
# h1, h2, h3 = st.columns([6,2,2])
#
# with h1:
#     st.markdown("""
#     <div style="display:flex;align-items:center;gap:12px;font-size:38px;font-weight:700">
#         <img src="https://upload.wikimedia.org/wikipedia/commons/6/6b/WhatsApp.svg" width="55">
#         WhatsApp Chat Analyzer
#     </div>
#     """, unsafe_allow_html=True)
#
# with h2:
#     st.toggle("🌙 Dark Mode", key="dark_mode")
#
# with h3:
#     if st.button("📄 Export PDF"):
#         st.session_state.export_pdf = True  # ✅ Set session_state to trigger PDF export
#
# st.markdown("---")
#
# # =====================================================
# # FILE UPLOAD
# # =====================================================
# uploaded_file = st.file_uploader("📂 Upload WhatsApp Chat (.txt)", type=["txt"])
#
# if uploaded_file:
#     data = uploaded_file.getvalue().decode("utf-8")
#     df = preprocess(data)
#
#     users = df["user"].unique().tolist()
#     if "group_notification" in users:
#         users.remove("group_notification")
#     users.sort()
#     users.insert(0, "Overall")
#
#     selected_user = st.selectbox("👤 Select User", users)
#
#     if st.button("🚀 Analyze Chat", use_container_width=True):
#
#         # ================= STATS =================
#         st.markdown('<div class="section">📊 Chat Overview</div>', unsafe_allow_html=True)
#         num_messages, words, media, links = helper.fetch_stats(selected_user, df)
#
#         c1, c2, c3, c4 = st.columns(4)
#         c1.markdown(f"<div class='stat'>💬<h4>Messages</h4><h2>{num_messages}</h2></div>", unsafe_allow_html=True)
#         c2.markdown(f"<div class='stat'>📝<h4>Words</h4><h2>{words}</h2></div>", unsafe_allow_html=True)
#         c3.markdown(f"<div class='stat'>📸<h4>Media</h4><h2>{media}</h2></div>", unsafe_allow_html=True)
#         c4.markdown(f"<div class='stat'>🔗<h4>Links</h4><h2>{links}</h2></div>", unsafe_allow_html=True)
#
#         # ================= TIMELINE =================
#         st.markdown('<div class="section">📅 Monthly Timeline</div>', unsafe_allow_html=True)
#         timeline = helper.monthly_timeline(selected_user, df)
#         fig, ax = plt.subplots(figsize=(10,4))
#         ax.plot(timeline["time"], timeline["message"], marker="o")
#         plt.xticks(rotation=45)
#         st.pyplot(fig)
#
#         # ================= ACTIVITY =================
#         st.markdown('<div class="section">🔥 Activity Insights</div>', unsafe_allow_html=True)
#         col1, col2 = st.columns(2)
#
#         with col1:
#             day = helper.week_activity_map(selected_user, df)
#             fig, ax = plt.subplots()
#             ax.bar(day.index, day.values)
#             st.pyplot(fig)
#
#         with col2:
#             month = helper.month_activity_map(selected_user, df)
#             fig, ax = plt.subplots()
#             ax.bar(month.index, month.values)
#             st.pyplot(fig)
#
#         # ================= HEATMAP =================
#         st.markdown('<div class="section">🌡 Weekly Heatmap</div>', unsafe_allow_html=True)
#         fig, ax = plt.subplots(figsize=(10,4))
#         sns.heatmap(helper.activity_heatmap(selected_user, df), ax=ax)
#         st.pyplot(fig)
#
#         # ================= BUSY USERS =================
#         if selected_user == "Overall":
#             st.markdown('<div class="section">👥 Most Active Users</div>', unsafe_allow_html=True)
#
#             x, new_df = helper.most_busy_users(df)
#
#             # Rename activity column to 'percentage' if it exists with different name
#             if 'percentage' not in new_df.columns:
#                 # Automatically pick the second column (assume first = 'user', second = value)
#                 col_names = new_df.columns.tolist()
#                 if len(col_names) >= 2:
#                     new_df = new_df.rename(columns={col_names[1]: 'percentage'})
#                 else:
#                     st.error("❌ Could not find activity column for progress display.")
#
#             # Ensure numeric for progress bar
#             new_df['percentage'] = new_df['percentage'].astype(float)
#
#             st.dataframe(
#                 new_df,
#                 hide_index=True,
#                 column_config={
#                     "user": st.column_config.TextColumn(
#                         "👤 User",
#                         help="Most active users in chat"
#                     ),
#                     "percentage": st.column_config.ProgressColumn(
#                         "Activity %",
#                         min_value=0,
#                         max_value=100,
#                         format="%.2f%%"
#                     )
#                 },
#                 use_container_width=True
#             )
#
#         # ================= WORD CLOUD =================
#         st.markdown('<div class="section">☁️ Word Cloud</div>', unsafe_allow_html=True)
#         fig, ax = plt.subplots()
#         ax.imshow(helper.create_wordcloud(selected_user, df))
#         ax.axis("off")
#         st.pyplot(fig)
#
#         # ================= COMMON WORDS =================
#         st.markdown('<div class="section">📝 Most Used Words</div>', unsafe_allow_html=True)
#         common = helper.most_common_words(selected_user, df)
#         fig, ax = plt.subplots()
#         ax.barh(common["word"], common["count"])
#         st.pyplot(fig)
#
#         # ================= EMOJIS =================
#         st.markdown('<div class="section">😄 Emoji Analysis</div>', unsafe_allow_html=True)
#         emoji_df = helper.emoji_helper(selected_user, df)
#
#         st.dataframe(
#             emoji_df,
#             hide_index=True,
#             column_config={
#                 "emoji": "Emoji",
#                 "count": st.column_config.ProgressColumn(
#                     "Usage",
#                     min_value=0,
#                     max_value=int(emoji_df["count"].max())
#                 )
#             },
#             use_container_width=True
#         )






# import streamlit as st
# from preprocessor import preprocess
# import helper
# import matplotlib.pyplot as plt
# import seaborn as sns
# from fpdf import FPDF
# import tempfile
# from io import BytesIO
# import os
#
# # =====================================================
# # PAGE CONFIG
# # =====================================================
# st.set_page_config(
#     page_title="WhatsApp Chat Analyzer",
#     page_icon="💬",
#     layout="wide",
#     initial_sidebar_state="collapsed"
# )
#
# # =====================================================
# # SESSION STATE
# # =====================================================
# if "dark_mode" not in st.session_state:
#     st.session_state.dark_mode = True
#
# if "export_pdf" not in st.session_state:
#     st.session_state.export_pdf = False
#
# # Initialize PDF and analysis tracking variables
# if "analyzed" not in st.session_state:
#     st.session_state.analyzed = False
#
# if "num_messages" not in st.session_state:
#     st.session_state.num_messages = 0
# if "words" not in st.session_state:
#     st.session_state.words = 0
# if "media" not in st.session_state:
#     st.session_state.media = 0
# if "links" not in st.session_state:
#     st.session_state.links = 0
#
# if "timeline" not in st.session_state:
#     st.session_state.timeline = None
# if "day" not in st.session_state:
#     st.session_state.day = None
# if "month" not in st.session_state:
#     st.session_state.month = None
# if "heatmap" not in st.session_state:
#     st.session_state.heatmap = None
# if "new_df" not in st.session_state:
#     st.session_state.new_df = None
# if "wordcloud" not in st.session_state:
#     st.session_state.wordcloud = None
# if "common" not in st.session_state:
#     st.session_state.common = None
# if "emoji_df" not in st.session_state:
#     st.session_state.emoji_df = None
#
#
# # =====================================================
# # THEME COLORS
# # =====================================================
# if st.session_state.dark_mode:
#     BG = "#0f172a"
#     CARD = "#111827"
#     TEXT = "#e5e7eb"
# else:
#     BG = "#f9fafb"
#     CARD = "#ffffff"
#     TEXT = "#111827"
#
# # =====================================================
# # CSS
# # =====================================================
# st.markdown(f"""
# <style>
# html, body {{
#     background-color: {BG};
#     color: {TEXT};
# }}
#
# header {{visibility: hidden;}}
#
# .card {{
#     background:{CARD};
#     padding:20px;
#     border-radius:18px;
#     box-shadow:0 10px 25px rgba(0,0,0,0.35);
#     margin-bottom:20px;
# }}
#
# .section {{
#     font-size:28px;
#     font-weight:600;
#     margin:40px 0 20px;
# }}
#
# .stat {{
#     text-align:center;
#     border-radius:18px;
#     padding:22px;
#     background:linear-gradient(135deg, #25D366, #128C7E);
#     color:black;
# }}
# </style>
# """, unsafe_allow_html=True)
#
# # =====================================================
# # HEADER (Updated)
# # =====================================================
# st.markdown("""
# <div style="display:flex;align-items:center;gap:12px;font-size:38px;font-weight:700">
#     <img src="https://upload.wikimedia.org/wikipedia/commons/6/6b/WhatsApp.svg" width="55">
#     WhatsApp Chat Analyzer
# </div>
# """, unsafe_allow_html=True)
#
# st.markdown("---")
#
# # =====================================================
# # FILE UPLOAD
# # =====================================================
# uploaded_file = st.file_uploader("📂 Upload WhatsApp Chat (.txt)", type=["txt"])
#
# if uploaded_file:
#     data = uploaded_file.getvalue().decode("utf-8")
#     df = preprocess(data)
#
#     users = df["user"].unique().tolist()
#     if "group_notification" in users:
#         users.remove("group_notification")
#     users.sort()
#     users.insert(0, "Overall")
#
#     selected_user = st.selectbox("👤 Select User", users)
#
#     if st.button("🚀 Analyze Chat", use_container_width=True):
#
#         # ================= STATS =================
#         st.markdown('<div class="section">📊 Chat Overview</div>', unsafe_allow_html=True)
#         num_messages, words, media, links = helper.fetch_stats(selected_user, df)
#
#         c1, c2, c3, c4 = st.columns(4)
#         c1.markdown(f"<div class='stat'>💬<h4>Messages</h4><h2>{num_messages}</h2></div>", unsafe_allow_html=True)
#         c2.markdown(f"<div class='stat'>📝<h4>Words</h4><h2>{words}</h2></div>", unsafe_allow_html=True)
#         c3.markdown(f"<div class='stat'>📸<h4>Media</h4><h2>{media}</h2></div>", unsafe_allow_html=True)
#         c4.markdown(f"<div class='stat'>🔗<h4>Links</h4><h2>{links}</h2></div>", unsafe_allow_html=True)
#
#         # ================= TIMELINE =================
#         st.markdown('<div class="section">📅 Monthly Timeline</div>', unsafe_allow_html=True)
#         timeline = helper.monthly_timeline(selected_user, df)
#         fig, ax = plt.subplots(figsize=(10,4))
#         ax.plot(timeline["time"], timeline["message"], marker="o")
#         plt.xticks(rotation=45)
#         st.pyplot(fig)
#
#         # ================= ACTIVITY =================
#         st.markdown('<div class="section">🔥 Activity Insights</div>', unsafe_allow_html=True)
#         col1, col2 = st.columns(2)
#
#         with col1:
#             day = helper.week_activity_map(selected_user, df)
#             fig, ax = plt.subplots()
#             ax.bar(day.index, day.values)
#             st.pyplot(fig)
#
#         with col2:
#             month = helper.month_activity_map(selected_user, df)
#             fig, ax = plt.subplots()
#             ax.bar(month.index, month.values)
#             st.pyplot(fig)
#
#         # ================= HEATMAP =================
#         st.markdown('<div class="section">🌡 Weekly Heatmap</div>', unsafe_allow_html=True)
#         fig, ax = plt.subplots(figsize=(10,4))
#         sns.heatmap(helper.activity_heatmap(selected_user, df), ax=ax)
#         st.pyplot(fig)
#
#         # ================= BUSY USERS =================
#         if selected_user == "Overall":
#             st.markdown('<div class="section">👥 Most Active Users</div>', unsafe_allow_html=True)
#             x, new_df = helper.most_busy_users(df)
#
#             if 'percentage' not in new_df.columns:
#                 col_names = new_df.columns.tolist()
#                 if len(col_names) >= 2:
#                     new_df = new_df.rename(columns={col_names[1]: 'percentage'})
#                 else:
#                     st.error("❌ Could not find activity column for progress display.")
#
#             new_df['percentage'] = new_df['percentage'].astype(float)
#
#             st.dataframe(
#                 new_df,
#                 hide_index=True,
#                 column_config={
#                     "user": st.column_config.TextColumn("👤 User", help="Most active users in chat"),
#                     "percentage": st.column_config.ProgressColumn("Activity %", min_value=0, max_value=100, format="%.2f%%")
#                 },
#                 use_container_width=True
#             )
#
#         # ================= WORD CLOUD =================
#         st.markdown('<div class="section">☁️ Word Cloud</div>', unsafe_allow_html=True)
#         fig, ax = plt.subplots()
#         ax.imshow(helper.create_wordcloud(selected_user, df))
#         ax.axis("off")
#         st.pyplot(fig)
#
#         # ================= COMMON WORDS =================
#         st.markdown('<div class="section">📝 Most Used Words</div>', unsafe_allow_html=True)
#         common = helper.most_common_words(selected_user, df)
#         fig, ax = plt.subplots()
#         ax.barh(common["word"], common["count"])
#         st.pyplot(fig)
#
#         # ================= EMOJIS =================
#         st.markdown('<div class="section">😄 Emoji Analysis</div>', unsafe_allow_html=True)
#         emoji_df = helper.emoji_helper(selected_user, df)
#
#         st.dataframe(
#             emoji_df,
#             hide_index=True,
#             column_config={
#                 "emoji": "Emoji",
#                 "count": st.column_config.ProgressColumn(
#                     "Usage",
#                     min_value=0,
#                     max_value=int(emoji_df["count"].max())
#                 )
#             },
#             use_container_width=True
#         )
#
#         # ================= PDF EXPORT BUTTON =================
#         if st.session_state.analyzed:
#             st.markdown("---")
#             if st.button("📄 Download PDF Report", key="pdf_export_button"):
#                 pdf = FPDF()
#                 pdf.add_page()
#                 pdf.set_font("Arial", "B", 16)
#                 pdf.cell(0, 10, f"WhatsApp Chat Analysis - {selected_user}", ln=True)
#                 pdf.ln(4)
#
#                 # Stats
#                 pdf.set_font("Arial", size=12)
#                 pdf.cell(0, 10, f"💬 Messages: {st.session_state.num_messages}", ln=True)
#                 pdf.cell(0, 10, f"📝 Words: {st.session_state.words}", ln=True)
#                 pdf.cell(0, 10, f"📸 Media: {st.session_state.media}", ln=True)
#                 pdf.cell(0, 10, f"🔗 Links: {st.session_state.links}", ln=True)
#                 pdf.ln(6)
#
#
#                 # Helper function
#                 def add_fig_to_pdf(fig, pdf_obj, width=180):
#                     import matplotlib.pyplot as plt
#                     import tempfile
#                     with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmpfile:
#                         fig.savefig(tmpfile.name, bbox_inches='tight')
#                         pdf_obj.image(tmpfile.name, x=15, w=width)
#                     plt.close(fig)
#
#
#                 # Timeline
#                 import matplotlib.pyplot as plt
#
#                 fig, ax = plt.subplots(figsize=(10, 4))
#                 ax.plot(st.session_state.timeline["time"], st.session_state.timeline["message"], marker="o")
#                 plt.xticks(rotation=45)
#                 add_fig_to_pdf(fig, pdf)
#
#                 # Activity
#                 fig, ax = plt.subplots()
#                 ax.bar(st.session_state.day.index, st.session_state.day.values)
#                 add_fig_to_pdf(fig, pdf)
#
#                 fig, ax = plt.subplots()
#                 ax.bar(st.session_state.month.index, st.session_state.month.values)
#                 add_fig_to_pdf(fig, pdf)
#
#                 # Heatmap
#                 import seaborn as sns
#
#                 fig, ax = plt.subplots(figsize=(10, 4))
#                 sns.heatmap(st.session_state.heatmap, cmap="coolwarm", ax=ax)
#                 add_fig_to_pdf(fig, pdf)
#
#                 # Busy Users
#                 if selected_user == "Overall" and st.session_state.new_df is not None:
#                     pdf.add_page()
#                     pdf.set_font("Arial", "B", 14)
#                     pdf.cell(0, 10, "👥 Most Active Users", ln=True)
#                     pdf.set_font("Arial", size=12)
#                     for _, row in st.session_state.new_df.iterrows():
#                         pdf.cell(0, 8, f"{row['user']} : {row['percentage']:.2f}%", ln=True)
#
#                 # Word Cloud
#                 fig, ax = plt.subplots(figsize=(6, 4))
#                 ax.imshow(st.session_state.wordcloud)
#                 ax.axis("off")
#                 add_fig_to_pdf(fig, pdf, width=180)
#
#                 # Common Words
#                 fig, ax = plt.subplots()
#                 ax.barh(st.session_state.common["word"], st.session_state.common["count"])
#                 add_fig_to_pdf(fig, pdf, width=180)
#
#                 # Emojis
#                 pdf.add_page()
#                 pdf.set_font("Arial", "B", 14)
#                 pdf.cell(0, 10, "😄 Emoji Analysis", ln=True)
#                 pdf.set_font("Arial", size=12)
#                 for _, row in st.session_state.emoji_df.iterrows():
#                     pdf.cell(0, 8, f"{row['emoji']} : {row['count']}", ln=True)
#
#                 # Save PDF to memory
#                 pdf_bytes = pdf.output(dest="S").encode("latin-1")
#                 pdf_buffer = BytesIO(pdf_bytes)
#
#                 st.download_button(
#                     label="⬇ Download Full PDF Report",
#                     data=pdf_buffer,
#                     file_name=f"whatsapp_chat_report_{selected_user}.pdf",
#                     mime="application/pdf",
#                     use_container_width=True,
#                     key="download_pdf_btn"
#                 )












import streamlit as st
from preprocessor import preprocess
import helper
import matplotlib.pyplot as plt
import seaborn as sns
from fpdf import FPDF
import tempfile
from io import BytesIO
import os

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="WhatsApp Chat Analyzer",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# SESSION STATE
# =====================================================
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True

if "export_pdf" not in st.session_state:
    st.session_state.export_pdf = False

if "analyzed" not in st.session_state:
    st.session_state.analyzed = False

# Initialize session_state variables for analysis results
for var in ["num_messages","words","media","links","timeline","day","month","heatmap","new_df","wordcloud","common","emoji_df"]:
    if var not in st.session_state:
        st.session_state[var] = None

# =====================================================
# THEME COLORS
# =====================================================
if st.session_state.dark_mode:
    BG = "#0f172a"
    CARD = "#111827"
    TEXT = "#e5e7eb"
else:
    BG = "#f9fafb"
    CARD = "#ffffff"
    TEXT = "#111827"

# =====================================================
# CSS
# =====================================================
st.markdown(f"""
<style>
html, body {{
    background-color: {BG};
    color: {TEXT};
}}
header {{visibility: hidden;}}
.card {{
    background:{CARD};
    padding:20px;
    border-radius:18px;
    box-shadow:0 10px 25px rgba(0,0,0,0.35);
    margin-bottom:20px;
}}
.section {{
    font-size:28px;
    font-weight:600;
    margin:40px 0 20px;
}}
.stat {{
    text-align:center;
    border-radius:18px;
    padding:22px;
    background:linear-gradient(135deg, #25D366, #128C7E);
    color:black;
}}
</style>
""", unsafe_allow_html=True)

# =====================================================
# HEADER (Updated)
# =====================================================
st.markdown("""
<div style="display:flex;align-items:center;gap:12px;font-size:38px;font-weight:700">
    <img src="https://upload.wikimedia.org/wikipedia/commons/6/6b/WhatsApp.svg" width="55">
    WhatsApp Chat Analyzer
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# =====================================================
# FILE UPLOAD
# =====================================================
uploaded_file = st.file_uploader("📂 Upload WhatsApp Chat (.txt)", type=["txt"])

if uploaded_file:
    data = uploaded_file.getvalue().decode("utf-8")
    df = preprocess(data)

    users = df["user"].unique().tolist()
    if "group_notification" in users:
        users.remove("group_notification")
    users.sort()
    users.insert(0, "Overall")

    selected_user = st.selectbox("👤 Select User", users)

    # ================= ANALYZE BUTTON =================
    if st.button("🚀 Analyze Chat", use_container_width=True):
        # ================= STATS =================
        num_messages, words, media, links = helper.fetch_stats(selected_user, df)
        st.session_state.num_messages = num_messages
        st.session_state.words = words
        st.session_state.media = media
        st.session_state.links = links

        c1, c2, c3, c4 = st.columns(4)
        c1.markdown(f"<div class='stat'>💬<h4>Messages</h4><h2>{num_messages}</h2></div>", unsafe_allow_html=True)
        c2.markdown(f"<div class='stat'>📝<h4>Words</h4><h2>{words}</h2></div>", unsafe_allow_html=True)
        c3.markdown(f"<div class='stat'>📸<h4>Media</h4><h2>{media}</h2></div>", unsafe_allow_html=True)
        c4.markdown(f"<div class='stat'>🔗<h4>Links</h4><h2>{links}</h2></div>", unsafe_allow_html=True)

        # ================= TIMELINE =================
        timeline = helper.monthly_timeline(selected_user, df)
        st.session_state.timeline = timeline
        st.markdown('<div class="section">📅 Monthly Timeline</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(10,4))
        ax.plot(timeline["time"], timeline["message"], marker="o")
        plt.xticks(rotation=45)
        st.pyplot(fig)

        # ================= ACTIVITY =================
        day = helper.week_activity_map(selected_user, df)
        month = helper.month_activity_map(selected_user, df)
        st.session_state.day = day
        st.session_state.month = month
        st.markdown('<div class="section">🔥 Activity Insights</div>', unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            fig, ax = plt.subplots()
            ax.bar(day.index, day.values)
            st.pyplot(fig)
        with col2:
            fig, ax = plt.subplots()
            ax.bar(month.index, month.values)
            st.pyplot(fig)

        # ================= HEATMAP =================
        heatmap = helper.activity_heatmap(selected_user, df)
        st.session_state.heatmap = heatmap
        st.markdown('<div class="section">🌡 Weekly Heatmap</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(10,4))
        sns.heatmap(heatmap, ax=ax)
        st.pyplot(fig)

        # ================= BUSY USERS =================
        new_df = None
        if selected_user == "Overall":
            x, new_df = helper.most_busy_users(df)
            if 'percentage' not in new_df.columns:
                col_names = new_df.columns.tolist()
                if len(col_names) >= 2:
                    new_df = new_df.rename(columns={col_names[1]: 'percentage'})
            new_df['percentage'] = new_df['percentage'].astype(float)
            st.session_state.new_df = new_df

            st.markdown('<div class="section">👥 Most Active Users</div>', unsafe_allow_html=True)
            st.dataframe(
                new_df,
                hide_index=True,
                column_config={
                    "user": st.column_config.TextColumn("👤 User", help="Most active users in chat"),
                    "percentage": st.column_config.ProgressColumn("Activity %", min_value=0, max_value=100, format="%.2f%%")
                },
                use_container_width=True
            )

        # ================= WORD CLOUD =================
        wordcloud = helper.create_wordcloud(selected_user, df)
        st.session_state.wordcloud = wordcloud
        st.markdown('<div class="section">☁️ Word Cloud</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots()
        ax.imshow(wordcloud)
        ax.axis("off")
        st.pyplot(fig)

        # ================= COMMON WORDS =================
        common = helper.most_common_words(selected_user, df)
        st.session_state.common = common
        st.markdown('<div class="section">📝 Most Used Words</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots()
        ax.barh(common["word"], common["count"])
        st.pyplot(fig)

        # ================= EMOJIS =================
        emoji_df = helper.emoji_helper(selected_user, df)
        st.session_state.emoji_df = emoji_df
        st.markdown('<div class="section">😄 Emoji Analysis</div>', unsafe_allow_html=True)
        st.dataframe(
            emoji_df,
            hide_index=True,
            column_config={
                "emoji": "Emoji",
                "count": st.column_config.ProgressColumn("Usage", min_value=0, max_value=int(emoji_df["count"].max()))
            },
            use_container_width=True
        )

        # Mark analysis done
        st.session_state.analyzed = True

from fpdf import FPDF

# ================= PDF EXPORT BUTTON (Outside analyze) =================
if st.session_state.analyzed:
    st.markdown("---")
    if st.button("Download PDF Report", key="pdf_export_button"):
        pdf = FPDF()
        pdf.add_page()

        # Helper to replace emojis with text
        def replace_emojis(text):
            emoji_map = {
                "💬": "[Messages]",
                "📝": "[Words]",
                "📸": "[Media]",
                "🔗": "[Links]",
                "😄": "[Emoji]"
            }
            for k, v in emoji_map.items():
                text = text.replace(k, v)
            return text

        # Title
        pdf.set_font("Arial", "B", 16)
        pdf.cell(0, 10, f"WhatsApp Chat Analysis - {selected_user}", ln=True)
        pdf.ln(4)

        # Stats
        pdf.set_font("Arial", "", 12)
        pdf.cell(0, 10, replace_emojis(f"💬 Messages: {st.session_state.num_messages}"), ln=True)
        pdf.cell(0, 10, replace_emojis(f"📝 Words: {st.session_state.words}"), ln=True)
        pdf.cell(0, 10, replace_emojis(f"📸 Media: {st.session_state.media}"), ln=True)
        pdf.cell(0, 10, replace_emojis(f"🔗 Links: {st.session_state.links}"), ln=True)
        pdf.ln(6)

        # Helper for figures
        def add_fig_to_pdf(fig, pdf_obj, width=180):
            import matplotlib.pyplot as plt
            import tempfile
            with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmpfile:
                fig.savefig(tmpfile.name, bbox_inches='tight')
                pdf_obj.image(tmpfile.name, x=15, w=width)
            plt.close(fig)

        # Timeline
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(st.session_state.timeline["time"], st.session_state.timeline["message"], marker="o")
        plt.xticks(rotation=45)
        add_fig_to_pdf(fig, pdf)

        # Activity
        fig, ax = plt.subplots()
        ax.bar(st.session_state.day.index, st.session_state.day.values)
        add_fig_to_pdf(fig, pdf)
        fig, ax = plt.subplots()
        ax.bar(st.session_state.month.index, st.session_state.month.values)
        add_fig_to_pdf(fig, pdf)

        # Heatmap
        fig, ax = plt.subplots(figsize=(10, 4))
        sns.heatmap(st.session_state.heatmap, cmap="coolwarm", ax=ax)
        add_fig_to_pdf(fig, pdf)

        # Busy Users
        if selected_user == "Overall" and st.session_state.new_df is not None:
            pdf.add_page()
            pdf.set_font("Arial", "B", 14)
            pdf.cell(0, 10, "Most Active Users", ln=True)
            pdf.set_font("Arial", "", 12)

            # Detect username column dynamically
            user_col = None
            for col in st.session_state.new_df.columns:
                if col.lower() in ["user", "name", "username"]:
                    user_col = col
                    break

            if user_col is None:
                pdf.cell(0, 8, "No username column found", ln=True)
            else:
                for _, row in st.session_state.new_df.iterrows():
                    percentage = row.get('percentage', 0)
                    pdf.cell(0, 8, f"{row[user_col]} : {percentage:.2f}%", ln=True)

        # Word Cloud
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.imshow(st.session_state.wordcloud)
        ax.axis("off")
        add_fig_to_pdf(fig, pdf, width=180)

        # Common Words
        fig, ax = plt.subplots()
        ax.barh(st.session_state.common["word"], st.session_state.common["count"])
        add_fig_to_pdf(fig, pdf, width=180)

        # Emojis
        pdf.add_page()
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, "Emoji Analysis", ln=True)
        pdf.set_font("Arial", "", 12)
        for _, row in st.session_state.emoji_df.iterrows():
            # Replace emoji with [Emoji] placeholder
            pdf.cell(0, 8, f"[Emoji] : {row['count']}", ln=True)

        # Save PDF to memory
        pdf_bytes = pdf.output(dest="S").encode("latin-1", errors="replace")
        pdf_buffer = BytesIO(pdf_bytes)

        st.download_button(
            label="⬇ Download Full PDF Report",
            data=pdf_buffer,
            file_name=f"whatsapp_chat_report_{selected_user}.pdf",
            mime="application/pdf",
            use_container_width=True,
            key="download_pdf_btn"
        )







