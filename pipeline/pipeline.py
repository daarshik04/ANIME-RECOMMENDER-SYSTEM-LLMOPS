from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from config.config import GROQ_API_KEY, MODEL_NAME
from utils.logger import get_logger
from utils.custom_exception import CustomException

logger = get_logger(__name__)

class AnimeRecommendationPipeline:
    def __init__(self, persist_dir="chroma_db"):
        try:
            logger.info("Initializing Recommendation Pipeline")

            vector_builder = VectorStoreBuilder(csv_path=" ",persist_dir=persist_dir)
            retriever = vector_builder.load_vectorstore().as_retriever()

            self.recommender = AnimeRecommender(retriever, GROQ_API_KEY, MODEL_NAME)
            logger.info("Recommendation Pipeline Initialized Successfully")

        except Exception as e:
            logger.error(f"Error initializing pipeline: {str(e)}")
            raise CustomException(f"Pipeline Initialization Failed: {e}")
        
    def recommend(self, query:str) -> str:
        try:
            logger.info(f"Received a Query:{query}")

            recommendation = self.recommender.get_recommendation(query)
            logger.info("Recommendation Generated Successfully")
            return recommendation
        except Exception as e:  
            logger.error(f"Error generating recommendation: {str(e)}")
            raise CustomException(f"Recommendation Generation Failed: {e}")    