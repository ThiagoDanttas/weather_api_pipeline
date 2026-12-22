from loguru import logger
from pipeline import Pipeline

class Main:

    @staticmethod
    def main():
        try:
            logger.info("Initializing pipeline task...")
            pipeline = Pipeline()
            pipeline.run()
            logger.info("Pipeline task completed!")
        except Exception as e:
            logger.error(f"An error occurred while running the pipeline: {e}", exc_info=True)
            raise


if __name__ == '__main__':
    Main.main()