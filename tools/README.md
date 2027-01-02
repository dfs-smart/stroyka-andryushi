# Озвучка

Фразы игры записаны голосом `baya` модели [Silero](https://github.com/snakers4/silero-models) `v5_6_ru`. Лицензия модели CC BY-NC-SA 4.0: только некоммерческое использование.

Ударения берутся из словаря `STRESS` в `index.html`. После новых фраз запись надо дополнить:

1. `record.py <модель.pt> index.html tools <папка mp3> 0 1`: записывает недостающие фразы (нужны пакеты `torch` и `lameenc`).
2. `pack.py index.html <папка mp3> voice.bin [игра-без-интернета.html]`: собирает `voice.bin`, в файл без интернета вкладывает и фото из папки `foto`. Затем поднять номер в `voice.bin?v=` в `index.html`.

Что игра сказала, а записи нет: `stroyka.unvoiced()` в консоли.
