# Burraco 3D Master

Il sito statico viene pubblicato da GitHub Pages sul dominio indicato nel file CNAME. La pagina italiana è nella radice e le versioni inglese, spagnola e francese si trovano in `en/`, `es/` e `fr/`.

Per modificare le pagine aggiorna `text.json` e `index.tpl` in questa cartella. Per aggiungere una traduzione controlla anche le destinazioni degli store e i due badge ufficiali della lingua. Dalla radice del repository esegui questi comandi con Python 3.10 o successivo.

```sh
python3 _site_src/build.py
python3 -B _site_src/check.py
python3 -m http.server --bind 127.0.0.1
```

Verifica in un browser i link a entrambi gli store, il cambio di lingua, le otto schermate, il ritorno dalla vista ingrandita e il collegamento alla privacy. Il telefono raffigurato in pagina mostra catture dal progetto Unity 1.7.02. La copertina è un’illustrazione promozionale originale. I badge provengono da Apple e Google. I font sono distribuiti con le licenze OFL in `assets/type/`.

La pagina privacy usa ancora `assets/css/site.css` e `assets/js/site.js`. I percorsi di questa pagina, di `app-ads.txt`, `dev.json` e delle promozioni sono usati da servizi esterni o dal gioco. Prima di un rilascio verifica la disponibilità via HTTPS sia dal dominio sia dal precedente indirizzo GitHub Pages, seguendo i reindirizzamenti.
