# DJ IA BEPO

Proyecto de DJ autónomo para Windows. Estado: diseño inicial, todavía no hay ejecutable.

## Arquitectura prevista
- Motor de audio Mixxx (GPL, conservar avisos y publicar código fuente correspondiente al distribuir).
- Biblioteca local: detectar carpeta Música de Windows, indexar originales sin moverlos y organizar nuevas descargas por género/artista.
- Proveedor configurable Zorvyn: GET https://www.zorvyn.duckdns.org/api/play con parámetro q; validar status y data.url, descargar únicamente música autorizada, verificar audio y evitar duplicados.
- DJ autónomo: análisis BPM, tonalidad, energía, frases, selección y transiciones; reserva de canciones y recuperación offline.
- GitHub Actions para compilar y probar Windows x64; GitHub Releases para distribuir instalador versionado.
- Actualizador: comprobar versión, verificar firma y hash, solicitar instalación fuera de una sesión, conservar datos y permitir recuperación. No ejecutar descargas no verificadas.

## Estado
Pendientes: importar motor, implementar biblioteca, proveedor, controlador DJ, interfaz, compilación, firma y actualizador. No hay release funcional todavía.
