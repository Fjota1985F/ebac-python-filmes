# Catálogo de filmes
Fonte de treino do curso em https://havokkmorands.github.io/movie-catalog/ conforme o [material de apoio](https://github.com/havokkmorands/multithreading).

Instale com `python -m pip install -r requirements.txt` e execute `python multithreading.py --threads 5`. O CSV sem cabeçalho contém título, lançamento, nota e sinopse. A escrita é feita pela thread principal, em ordem de catálogo, após o término de todas as consultas.

## Tempos observados
- 3 threads, 30 filmes, 10.66 s
- 5 threads, 30 filmes, 5.92 s
