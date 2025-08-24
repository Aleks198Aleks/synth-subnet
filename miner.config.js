// miner.config.js
module.exports = {
  apps: [
    {
      name: 'miner',
      interpreter: 'python3',
      script: './neurons/miner.py',
      args: '--netuid 247 --subtensor.network test --wallet.name staging_treasury --wallet.hotkey miner --axon.port 8091 --logging.debug',
      env: {
        PYTHONPATH: '.' // Это критически важно для избежания ModuleNotFoundError
      },
    },
  ],
};
