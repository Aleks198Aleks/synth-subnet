#### РЕЗУЛЬТАТЫ

Интегрировал GARCH-модель в систему


#### Улучшить!!!
Экспериментировать с более сложными моделями (Chronos, Transformer-based и т.д.)


# Проверка валидатора: -> Валидация успешна
curl -s "https://api.synthdata.co/validation/miner?uid=123"
{"validated":true,"reason":"","response_time":"7.798419713973999"}


# Результат Scoriing: -> Scoring работает
curl -s "https://synth.mode.network/validation/scores/latest?asset=BTC&miner_uid=123" | grep -o '{"miner_uid":123[^}]*}'
{"miner_uid":123,"asset":"BTC","prompt_score":19.52105600823802,"scored_time":"2025-08-24T17:37:00Z","crps":1235.5184544036424}


#### Сложности при реализации
Настройка сети, проверка работоспособности майнера, выбор модели(поднял НЕ на RunPod) + Работа на Ноутбуке(Слабая видяха)





