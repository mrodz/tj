import shelve
from definitions import CACHE_PATH, LOGGER

def get_data(key, computed_value = lambda: None, *, recompute = False):
    with shelve.open(CACHE_PATH) as db:
        if recompute or not key in db:
            LOGGER.debug(f"Creating new value for {key}")
            value = computed_value()

            if not isinstance(value, str):
                raise ValueError("value was not a string")

            db[key] = value

            return value
        else:
            LOGGER.debug(f"Using cached value for {key}")
            value = db[key]
            return value
