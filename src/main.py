import csv
from definitions import LOGGER
import logging
import scraper
from pathlib import Path


def write_to_csv(path: str, stores: list[scraper.Shop]):
    p = Path(path)
    
    if not p.suffix.lower() == ".csv":
        raise RuntimeError(f"cannot write to {path}")
    
    with open(path, "w", newline="", encoding="utf-8") as output:
        wr = csv.writer(output, quoting=csv.QUOTE_ALL)
        
        wr.writerow(scraper.Shop.keys())
        wr.writerows([store.values() for store in stores])
    


def main():
    logging.basicConfig(level=logging.INFO)

    stores = scraper.scrape()
    write_to_csv('/Users/mateo/Code/trader joes/output/out.csv', stores)
    
    LOGGER.info("done")
    

if __name__ == '__main__':
    main()