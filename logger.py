from datetime import datetime

class Logger:
    """
    Simple logging class that prepends timestamps to messages.
    Usage:
        logger = Logger()
        logger.info("Loading model...")
    """

    _instance = None  # class-level attribute to store the singleton instance

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
            # Any additional initialization can go here
        return cls._instance
    
    @staticmethod
    def _timestamp():
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def info(self, message):
        print(f"{self._timestamp()} [INFO] {message}")

    def warn(self, message):
        print(f"{self._timestamp()} [WARN] {message}")

    def error(self, message):
        print(f"{self._timestamp()} [ERROR] {message}")
