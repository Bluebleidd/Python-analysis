# Program analizujący Popularność Języków Programowania (GitHub vs TIOBE)

Projekt porównuje trendy w nowych repozytoriach GitHub z indeksem popularności TIOBE.

## Instalacja

Wymagany jest Python w wersji 3.x. oraz dodatkowe biblioteki, które można zainstalować komendą:
```bash
pip install -r requirements.txt
```
## Konfiguracja

Plik z kluczami API GitHuba nie jest śledzony przez Git. Aby uruchomić skrypt, wykonaj poniższe kroki:

1. Znajdź w głównym folderze plik **`config_example.py`**.
2. Zmień jego nazwę na **`config.py`**.
3. Otwórz `config.py` i w polu `GITHUB_TOKEN` wklej swój klucz dostępu:
   ```python
   GITHUB_TOKEN = "TWÓJ_TOKEN_TUTAJ"
   ```

## Uruchomienie

Skrypt uruchamiany jest za pomocą komendy:
```bash
python main.py
```