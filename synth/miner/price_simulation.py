import requests
import numpy as np
import pickle
from pathlib import Path

# Hermes Pyth API documentation: https://hermes.pyth.network/docs/

SIMPLE_PARAMS_PATH = Path('simple_garch_params.pkl')

try:
    with open(SIMPLE_PARAMS_PATH, 'rb') as f:
        SIMPLE_PARAMS = pickle.load(f)
    print("Простые параметры загружены!")
except:
    print("Используем стандартные параметры")
    SIMPLE_PARAMS = {
        'BTC': {'base_volatility': 0.02},
        'ETH': {'base_volatility': 0.025},
        'XAU': {'base_volatility': 0.008},
        'SOL': {'base_volatility': 0.03}
    }

TOKEN_MAP = {
    "BTC": "e62df6c8b4a85fe1a67db44dc12de5db330f7ac66b72dc658afedf0f4a415b43",
    "ETH": "ff61491a931112ddf1bd8147cd1b641375f79f5825126d665480874634fd0ace",
    "XAU": "765d2ba906dbc32ca17cc11f5310a89e9ee1f6420508c63861f2f8ba4ee34bb2",
    "SOL": "ef0d8b6fda2ceba41da15d4095d1da392a0d2f8ed0c6c7bc0f4cfac8c280b56d",
}

pyth_base_url = "https://hermes.pyth.network/v2/updates/price/latest"


def get_asset_price(asset="BTC"):
    try:
        pyth_params = {"ids[]": [TOKEN_MAP[asset]]}
        response = requests.get(pyth_base_url, params=pyth_params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            asset_data = data.get("parsed", [])[0]
            price = int(asset_data["price"]["price"])
            expo = int(asset_data["price"]["expo"])
            return price * (10 ** expo)
    except:
        pass
    return None


def simulate_improved_price_path(current_price, time_increment, time_length, asset="BTC"):
    """
    ПРОСТАЯ но улучшенная симуляция с кластеризацией волатильности
    """
    params = SIMPLE_PARAMS.get(asset, {'base_volatility': 0.02})
    base_sigma = params['base_volatility']

    num_steps = int(time_length / time_increment)

    price_path = [current_price]
    current_volatility = base_sigma

    for i in range(num_steps):
        if np.random.random() < 0.1:  # 10% chance to change volatility
            current_volatility = base_sigma * np.random.uniform(0.5, 2.0)

        dt = time_increment / 3600
        change = np.random.normal(0, current_volatility * np.sqrt(dt))
        new_price = price_path[-1] * (1 + change)
        price_path.append(new_price)

    return np.array(price_path)


def simulate_crypto_price_paths(
        current_price, time_increment, time_length, num_simulations, sigma, asset="BTC"
):
    """
    Основная функция - теперь использует улучшенную симуляцию
    """
    price_paths = []
    for _ in range(num_simulations):
        price_path = simulate_improved_price_path(
            current_price, time_increment, time_length, asset
        )
        price_paths.append(price_path)

    return np.array(price_paths)


def simulate_single_price_path(current_price, time_increment, time_length, sigma):
    return simulate_improved_price_path(current_price, time_increment, time_length, "BTC")