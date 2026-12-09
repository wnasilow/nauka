# Nauka

Strony do nauki na GitHub Pages: https://wnasilow.github.io/nauka/

- `kpp/` – kurs przed recertyfikacją KPP (postęp w localStorage, eksport/import na stronie kursu)
- `manchester/` – fiszki z zestawu Quizlet „Manchester”, aktualizowane automatycznie z serwera (strona, podcast `feed.xml`, PDF, EPUB)
- `hiszpanski/` – podstawy hiszpańskiego A1–A2 z notatek Wojtka (karty.json; PDF, EPUB i nagrania robi `hiszpanski/narzedzia/generuj.py`, audio edge-tts na serwerze nieciecz; bez nagrań strona czyta głosem przeglądarki)
- `dzis/` – codzienna lista zadań (języki, KPP, kursy, algorytmy, boks) z linkami otwierającymi aplikacje; `jezyki/` przekierowuje tutaj
- `wideo/` – kurs H.264 i streamingu (vcodex, Demuxed, Stanford EE398A), odhaczanie z synchronizacją
- `wideo/podcast/` – podcast Codec Talk (EN, Ryan i Sonia, edge-tts): odtwarzacz z odhaczaniem, `feed.xml`, transkrypcje w `tekst/`
- `wideo/fiszki/` – 150 fiszek z terminami kodowania audio/wideo (Codec Talk, Richardson): powtórki w przegródkach z synchronizacją `wideo_fiszki`, filtr tematów, kierunek, nagrania edge-tts (`a/`), powtórki do słuchania (`drill/`), PDF i EPUB; generator w `zrodla/`
- `cpp/fiszki/` – 176 fiszek C++: wszystkie pojęcia toru Exercism C++ (kolejność toru, ćwiczenie przy każdym temacie) plus ★ dodatki z C++ Talk (RAII, move, szablony, ranges, współbieżność); kod na odwrocie, synchronizacja `cpp_fiszki`, nagrania, PDF, EPUB; generator w `zrodla/`
- `cpp/` – podcast C++ Talk (EN), ten sam układ; polskie wersje obu w `pl/` (render_pl.py: głosy Marek/Zofia, terminy [[...]] angielskimi głosami); oba buduje `budowa.py` na serwerze nieciecz z katalogów `/mnt/dane/podcast_kodeki` i `/mnt/dane/podcast_cpp`
