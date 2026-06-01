import logging

def setup_logger():
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG)

    if any(
        isinstance(handler, logging.FileHandler) and handler.baseFilename == "trading_bot.log"
        for handler in logger.handlers
    ):
        return logger

    # Create file handler which logs even debug messages
    fh = logging.FileHandler("trading_bot.log")
    fh.setLevel(logging.DEBUG)

    # Create formatter and add it to the handler
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    fh.setFormatter(formatter)

    logger.addHandler(fh)
    return logger