import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline
from dotenv import load_dotenv

st.set_page_config(page_title="Anime Recommendation System", layout="wide")
load_dotenv()

@st.cache_resource
def init_pipeline():
    return AnimeRecommendationPipeline()

pipeline = init_pipeline()

st.title("Anime Recommendation System")

query = st.text_input("Enter an anime title to get recommendations: eg. High School DxD for playfulness")
if query:
    with st.spinner("Generating recommendations for you......"):
        response = pipeline.recommend(query)
        st.markdown("### Recommendations:")
        st.write(response)

        
# import streamlit as st
# from pipeline.pipeline import AnimeRecommendationPipeline
# from dotenv import load_dotenv
# import time

# # ------------------------------
# # PAGE CONFIG
# # ------------------------------

# st.set_page_config(
#     page_title="Anime Intelligence Engine",
#     page_icon="🎌",
#     layout="wide",
# )

# load_dotenv()

# # ------------------------------
# # CUSTOM CSS (Professional UI)
# # ------------------------------

# st.markdown("""
# <style>

# body{
# background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
# }

# .main-title{
# font-size:50px;
# font-weight:700;
# text-align:center;
# background: -webkit-linear-gradient(#ff9966,#ff5e62);
# -webkit-background-clip:text;
# -webkit-text-fill-color:transparent;
# }

# .subtitle{
# text-align:center;
# color:#cfd8dc;
# margin-bottom:30px;
# }

# .recommend-card{
# background:rgba(255,255,255,0.05);
# padding:20px;
# border-radius:15px;
# backdrop-filter: blur(12px);
# box-shadow:0 8px 20px rgba(0,0,0,0.3);
# margin-bottom:20px;
# transition:0.3s;
# }

# .recommend-card:hover{
# transform:scale(1.02);
# box-shadow:0 12px 30px rgba(0,0,0,0.5);
# }

# .score{
# color:#ffcc70;
# font-weight:bold;
# }

# </style>
# """, unsafe_allow_html=True)

# # ------------------------------
# # LOAD PIPELINE
# # ------------------------------

# @st.cache_resource
# def init_pipeline():
#     return AnimeRecommendationPipeline()

# pipeline = init_pipeline()

# # ------------------------------
# # HEADER
# # ------------------------------

# st.markdown('<p class="main-title">🎌 Anime Intelligence Engine</p>', unsafe_allow_html=True)
# st.markdown('<p class="subtitle">AI-Powered Anime Discovery & Recommendation System</p>', unsafe_allow_html=True)

# # ------------------------------
# # SIDEBAR CONTROLS
# # ------------------------------

# st.sidebar.title("⚙ Recommendation Settings")

# mode = st.sidebar.selectbox(
#     "Recommendation Mode",
#     [
#         "Smart Hybrid",
#         "Similar Anime",
#         "Story Driven",
#         "Visual / Aesthetic",
#         "Experimental AI Mode"
#     ]
# )

# top_k = st.sidebar.slider(
#     "Number of Recommendations",
#     3,
#     20,
#     8
# )

# year_filter = st.sidebar.slider(
#     "Release Year Filter",
#     1990,
#     2025,
#     (2005,2024)
# )

# popularity = st.sidebar.selectbox(
#     "Popularity Preference",
#     ["Any","Hidden Gems","Mainstream Hits"]
# )

# # ------------------------------
# # SEARCH AREA
# # ------------------------------

# query = st.text_input(
#     "🔎 Enter an Anime Title",
#     placeholder="Example: High School DxD, Attack on Titan, Death Note"
# )

# generate = st.button("🚀 Generate Recommendations")

# # ------------------------------
# # RECOMMENDATION ENGINE
# # ------------------------------

# if generate and query:

#     with st.spinner("🧠 AI is analyzing anime universe..."):

#         progress = st.progress(0)

#         for i in range(100):
#             time.sleep(0.01)
#             progress.progress(i+1)

#         response = pipeline.recommend(query)

#     st.success("Recommendations Generated!")

#     st.divider()

#     st.subheader("✨ Recommended Anime")

#     cols = st.columns(2)

#     for i, rec in enumerate(response):
#         with cols[i % 2]:

#             st.markdown(f"""
#             <div class="recommend-card">
#             <h3>🎬 {rec}</h3>
#             <p class="score">Recommended for you based on similarity.</p>
#             </div>
#             """, unsafe_allow_html=True)

#             with st.expander("Why was this recommended?"):
#                 st.write("This anime shares similar themes, genre, or storytelling patterns with your query.")

# # ------------------------------
# # FOOTER
# # ------------------------------

# st.divider()

# st.caption("Anime Intelligence Engine • Built with AI + Streamlit")
