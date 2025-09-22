
# API de creación de documentos con métricas en Prometheus y Grafana

Este proyecto es una **API en Python/Django** que permite registrar documentos y exponer métricas personalizadas a **Prometheus**, las cuales pueden ser visualizadas en **Grafana**.

---

## Tecnologías utilizadas
-> [Python 3.11](https://www.python.org/)
-> [Django REST Framework](https://www.django-rest-framework.org/)
-> [PostgreSQL](https://www.postgresql.org/)
-> [Prometheus](https://prometheus.io/)
-> [Grafana](https://grafana.com/)

---

## Endpoints principales

### Crear documento
Método POST http://localhost:8000/api/document/
JSON body
{
  "pge_document_code": "code52814",
  "group": "A1"
}

-----

## Métricas personalizadas en Prometheus
documents_created_total → número total de documentos creados exitosamente.
documents_exists_total → intentos de crear documentos duplicados.
documents_invalid_total → número de requests inválidas.
document_request_latency_seconds → histograma de latencia para la vista new_document.

Las métricas:
http://localhost:8000/metrics


🐳 Levantar con Docker
El proyecto incluye un docker-compose.yml con 4 servicios:

Si no tienes la extensión de docker en tu editor de código ->
docker-compose up --build


postgres -> base de datos
django -> aplicación principal
prometheus -> recolector de métricas
grafana -> dashboard para visualizar métricas

Acceder a los servicios:
API Django -> http://localhost:8000
Prometheus -> http://localhost:9090
Grafana -> http://localhost:3000

-----------
## Dashboard en Grafana

Puedes importar directamente un dashboard de ejemplo para visualizar las métricas de la API.

1. Entrar a Grafana -> **Dashboards > Import**  
2. Pegar el siguiente JSON en el editor:  

{
  "id": null,
  "title": "Django new_document Metrics",
  "tags": ["django", "prometheus", "new_document"],
  "timezone": "browser",
  "schemaVersion": 36,
  "version": 1,
  "refresh": "5s",
  "panels": [
    {
      "type": "timeseries",
      "title": "Documents Created vs Duplicates vs Invalid",
      "gridPos": { "x": 0, "y": 0, "w": 24, "h": 8 },
      "targets": [
        { "expr": "documents_created_total", "legendFormat": "Created", "refId": "A" },
        { "expr": "documents_exists_total", "legendFormat": "Duplicates", "refId": "B" },
        { "expr": "documents_invalid_total", "legendFormat": "Invalid", "refId": "C" }
      ]
    },
    {
      "type": "timeseries",
      "title": "Request Latency (avg)",
      "gridPos": { "x": 0, "y": 8, "w": 12, "h": 8 },
      "targets": [
        {
          "expr": "rate(document_request_latency_seconds_sum[5m]) / rate(document_request_latency_seconds_count[5m])",
          "legendFormat": "Avg latency (s)",
          "refId": "A"
        }
      ]
    },
    {
      "type": "timeseries",
      "title": "Request Latency (p95)",
      "gridPos": { "x": 12, "y": 8, "w": 12, "h": 8 },
      "targets": [
        {
          "expr": "histogram_quantile(0.95, sum(rate(document_request_latency_seconds_bucket[5m])) by (le))",
          "legendFormat": "p95 latency (s)",
          "refId": "A"
        }
      ]
    }
  ]
}

-------

Para jugar con las métricas modificar la línea de views cambiando la consulta a la base de datos por:

if not PgeDocument.objects.filter(pge_document_code=document_code).exists():
    serializer.save()

-------


