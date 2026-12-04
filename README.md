# exa_03_aarauz_cchac-n
dos de los que se paran

# Guía de pruebas - API de Artículos

*Proyecto:* Exa#3 - César Chacón y Aryen Arauz
*Herramienta:* Postman
*Servidor:* http://127.0.0.1:5000
*Base de datos:* MongoDB, base articulos_db, colección articulos

---

## 1. Acerca de (GET)

- *Método:* GET
- *URL:* http://127.0.0.1:5000/acerca-de
- *Body:* no requiere

---

## 2. Crear artículo (POST)

- *Método:* POST
- *URL:* http://127.0.0.1:5000/articulos
- *Body:* raw → JSON

json
{
  "titulo": "Mi primer artículo",
  "descripcion": "Prueba de la API",
  "cuerpo": "Contenido de prueba",
  "autor": "Aryen"
}


---

## 3. Consultar artículo por ID (GET)

- *Método:* GET
- *URL:* http://127.0.0.1:5000/articulos/ID_AQUI
- *Body:* no requiere

---

## 4. Modificar cuerpo del artículo (PUT)

- *Método:* PUT
- *URL:* http://127.0.0.1:5000/articulos/ID_AQUI
- *Body:* raw → JSON

json
{
  "cuerpo": "Cuerpo modificado desde Postman"
}


---

## 5. Agregar comentario (POST)

- *Método:* POST
- *URL:* http://127.0.0.1:5000/articulos/ID_AQUI/comentarios
- *Body:* raw → JSON

json
{
  "comentario": "Buen artículo",
  "autor": "Lector"
}


---

## 6. Listar todos los artículos (GET)

- *Método:* GET
- *URL:* http://127.0.0.1:5000/articulos
- *Body:* no requiere

---

## 7. Eliminar artículo (DELETE)

- *Método:* DELETE
- *URL:* http://127.0.0.1:5000/articulos/ID_AQUI
- *Body:* no requiere