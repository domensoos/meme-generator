# Meme Generator

Spletna aplikacija, ki na naloženo sliko doda zgornji in spodnji tekst in prikaže meme v brskalniku. Narejena je v Pythonu s Flaskom in Pillowom.

## Zagon z Dockerjem

```bash
docker build -t meme-generator .
docker run -p 8000:5000 meme-generator
```

Odpri http://localhost:8000.
