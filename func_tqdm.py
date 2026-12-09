from tqdm import tqdm
import time

# крутим смужку загрузки шоб показати шо прога шось робить
def test_tqdm():
    # імітуєм загрузку на 5 кроків
    for _ in tqdm(range(5), desc="tqdm прогрес"):
        time.sleep(0.05)
