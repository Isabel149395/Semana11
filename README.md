# Práctica Semana 11 — Desarrollo de Aplicaciones Web (IS093A)

Aplicación web con **Django 5.x** aplicando el patrón **MTV**: URLs, vistas FBV/CBV,
plantillas con herencia y modelos con ORM (SQLite).

## Requisitos
- Python 3.11+
- pip

## Instalación y ejecución

```bash
# 1. Entorno virtual
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 2. Dependencias
pip install -r requirements.txt

# 3. Verificar y migrar
python manage.py check
python manage.py makemigrations
python manage.py migrate

# 4. (Opcional) Poblar datos de ejemplo
python manage.py shell
# >>> from catalogo.models import Producto
# >>> Producto.objects.create(nombre="teclado mecánico", precio=120.50, stock=10)
# >>> Producto.objects.create(nombre="mouse gamer", precio=80.00, stock=5)
# >>> Producto.objects.create(nombre="monitor 24'", precio=650.00, stock=0)

# 5. Servidor
python manage.py runserver
```

Rutas:
- Inicio (FBV):    http://127.0.0.1:8000/
- Catálogo (CBV):  http://127.0.0.1:8000/productos/
- Admin:           http://127.0.0.1:8000/admin/  (crear superusuario con `createsuperuser`)

## Mapa de pasos de la guía
| Paso | Concepto | Archivos |
|------|----------|----------|
| 1 | Proyecto, app, INSTALLED_APPS | `manage.py`, `tienda/settings.py` |
| 2 | Routing con include() y name | `tienda/urls.py`, `catalogo/urls.py` |
| 3 | FBV + CBV (ListView) | `catalogo/views.py` |
| 4 | Plantillas: herencia, bloques, tags, filtros | `catalogo/templates/catalogo/*.html` |
| 5 | Modelo, migraciones, ORM | `catalogo/models.py`, `catalogo/migrations/` |

## Tests
```bash
python manage.py test
```

## Notas de laboratorio
- `db.sqlite3` está en `.gitignore` (no se versiona).
- 75% de configuración escrita manualmente; usos de IA documentados con
  `# IA: [problema] → Solución manual: [explicación]`.
