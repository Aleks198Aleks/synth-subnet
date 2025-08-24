import yfinance as yf
from arch import arch_model
import pickle

assets = {
    'BTC': {'symbol': 'BTC-USD', 'volatility': 0.02},
    'ETH': {'symbol': 'ETH-USD', 'volatility': 0.025},
    'XAU': {'symbol': 'GC=F', 'volatility': 0.008},
    'SOL': {'symbol': 'SOL-USD', 'volatility': 0.03}
}


garch_params = {}

for asset, config in assets.items():
    print(f"Обучаем простую модель для {asset}...")

    try:
        data = yf.download(config['symbol'], period='1mo', interval='1h')

        if len(data) > 10:
            returns = data['Close'].pct_change().dropna() * 100

            model = arch_model(returns, vol='Garch', p=1, q=1)
            fitted_model = model.fit(disp='off')

            garch_params[asset] = {
                'omega': fitted_model.params['omega'],
                'alpha': fitted_model.params['alpha[1]'],
                'beta': fitted_model.params['beta[1]'],
                'base_volatility': config['volatility']
            }
            print(f"Модель для {asset} готова!")
        else:
            garch_params[asset] = {'base_volatility': config['volatility']}
            print(f"Используем базовую волатильность для {asset}")

    except:
        garch_params[asset] = {'base_volatility': config['volatility']}
        print(f"Ошибка, используем базовые значения для {asset}")

with open('simple_garch_params.pkl', 'wb') as f:
    pickle.dump(garch_params, f)

print("Все простые модели сохранены!")