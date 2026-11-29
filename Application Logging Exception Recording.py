import logging

# Configure logging to write to both a file ('app_execution.log') and the console
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("app_execution.log", mode="w"),
        logging.StreamHandler()
    ]
)


def divide_numbers(a, b):
    logging.debug(f"divide_numbers called with arguments: a={a}, b={b}")
    try:
        if b == 0:
            logging.warning("Denominator is zero; division will raise an exception.")
        result = a / b
        logging.info(f"Division successful: {a} / {b} = {result}")
        return result
    except ZeroDivisionError:
        # logging.exception automatically captures the full traceback at ERROR level
        logging.exception("Error occurred while attempting division by zero!")
        return None


if __name__ == "__main__":
    logging.info("Application started.")

    divide_numbers(20, 4)
    divide_numbers(10, 0)

    logging.critical("Simulated critical system shutdown check.")
    logging.info("Application finished.")
