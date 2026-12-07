# Amadeus para Android · Interfaz Carmesí 6.7

Amadeus es un prototipo de asistente conversacional en español con una interfaz de llamada. Este repositorio contiene el código web de la versión 6.7 extraído de su APK. El HTML incluye los controles de llamada, la lógica de conversación, los subtítulos y la animación del retrato. El proceso de voz se ejecuta en un Web Worker.

## Archivos

| Archivo | Contenido |
| --- | --- |
| [interfaz/index.html](interfaz/index.html) | HTML, estilos y JavaScript de la interfaz. Los recursos incrustados se identifican mediante marcadores SHA-256 para poder revisar el código por separado. |
| [interfaz/speech/voice.js](interfaz/speech/voice.js) | Síntesis local con Piper y ONNX Runtime, y cálculo de la amplitud de voz para mover los labios. |
| [avisos/](avisos/) | Créditos de la voz y avisos de los componentes distribuidos con el APK. |
| [preparar.py](preparar.py) | Recupera los recursos de una copia local del APK y los combina con los archivos editables del repositorio. |

## Reconstruir la interfaz

Necesitas Python 3 y una copia de `Amadeus_Carmesi_6.7.apk`. Desde la carpeta del repositorio ejecuta esta orden, ajustando la ruta al APK.

```bash
python3 preparar.py "/ruta/Amadeus_Carmesi_6.7.apk"
```

El resultado queda en `build/index.html` y `build/speech/`. Si editas la interfaz o el proceso de voz, vuelve a ejecutar la orden para incorporar los cambios. El script usa el retrato, los audios y los componentes de inferencia del APK local.

La aplicación original carga estos archivos dentro de una WebView de Android. Las funciones que abren aplicaciones, consultan la red o controlan el micrófono a través de Android dependen de su capa nativa. Para compilar un APK también se necesitan el proyecto Android y esa implementación nativa.
