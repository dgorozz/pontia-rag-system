# Servicio RAG de noticias ElPaís

Este repositorio recoge el sistema RAG diseñado para el ejercicio final del módulo de base de datos vectoriales de Pontia.

## Estructura del repositorio

El respositorio tiene el codebase principal en el directorio `src`. En él se definen los esquemas, prompts, cadenas y todo lo necesario para la API y la comunicación con el resto de servicios.

En el directorio `ingestion` se encuentran los scripts para la obtención de artículos (`retrieve.py`) y su ingesta (`ingest.py`) en la base de datos vectorial. Este servicio tiene su propio Dockerfile y sus requirements.

En `chroma-config` se almacena el archivo de configuración para Chroma. Será necesario pasarle la ruta de este archivo como variable de entorno para que pueda reconocerlo.

## Lanzamiento de servicios

En `compose.yaml` se lanzan 4 servicios:

- Una instancia de Chroma DB como la base de datos vectorial. Se monta el archivo de configuración en una ruta y se pasa esta ruta como variable de entorno en `CONFIG_PATH`. El servicio se lanza en el puerto 8000. Los datos se montan sobre una ruta local `chroma-data`. En Chroma, las configuraciones de HNSW o similares se realizan al crear la colección (en el archivo `ingestion/ingest.py`). La única config que se me ha modificado es el la métrica de búsqueda, de `l2` a `cosine`. El resto se mantienen con su valor por defecto. 
- Una instancia de Ollama como servidor de modelos. Se creará un volumen para almacenar los datos de Ollama (modelos). Le damos acceso a las GPUs (**Nota**: requiere tener instalado NVIDIA Container Toolkit. Si no se requiere GPU, comentar esas líneas). También se ha añadido un script de bash (`run_ollama_and_pull_models.sh`) que se encarga de hacer pull de los dos modelos necesarios (el llm y el modelo de embeddings).
- El servicio de ingestión periódica.
- El servicio FastAPI, expuesta en el puerto 8001.

Ejecutar `docker compose up` sobre la raíz del repositorio para lanzar los cuatro servicios. La primera vez tardará bastante, ya que tiene que hacer pull de los dos modelos (aproximadamente 5 GBs en total).

## Uso de la herramienta

Para usar la herramienta, lanzar una petición `POST` al endpoint `/rag` con un payload como el ejemplo siguiente:

```json
{
    "question": "cuáles son las últimas novedades sobre Donald Trump?",
}
```

La respuesta será un JSON con este esquema:

```JSON
{
    "answer": <respuesta>,
    "urls": [<url1>, <url2>, ...]
}
```

## Nota

Durante el desarrollo de la práctica, me he encontrado con algunos problemas al hacer pull de modelos de los repositorios de Ollama. Dado que el horario coincidía con horarios de partidos de La Liga de fútbol de España, intuyo que el problema pudiera ser las restricciones que se hacen en el país contra la piratería en servidores Cloudflare. Espero que no suceda, al menos, en el momento de la corrección del ejercicio.

Si por cualquier motivo la descarga no se realiza en los 50 retries definidos en el healthcheck pero no es un problema como el mencionado anteriormente, aumentar las retries o el intervalo de tiempo para darle más tiempo a la descarga.
