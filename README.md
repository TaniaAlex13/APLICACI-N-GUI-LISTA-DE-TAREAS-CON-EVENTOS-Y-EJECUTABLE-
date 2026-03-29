# 📝 Aplicación GUI - Lista de Tareas

## 📌 Descripción

Este proyecto consiste en una aplicación de escritorio desarrollada en Python utilizando Tkinter. Permite gestionar tareas diarias mediante una interfaz gráfica interactiva.

El sistema sigue una arquitectura modular por capas, separando la lógica de negocio, los modelos y la interfaz de usuario.

---

## 🎯 Funcionalidades

* ✔ Añadir nuevas tareas
* ✔ Marcar tareas como completadas
* ✔ Eliminar tareas
* ✔ Visualización dinámica de tareas
* ✔ Cambio visual al completar tareas ([Hecho])

---

## 🎮 Manejo de Eventos

La aplicación implementa eventos avanzados:

* ⌨️ **Teclado**

  * `Enter` → Añadir tarea

* 🖱️ **Ratón**

  * Doble clic → Marcar tarea como completada

---

## 🧱 Arquitectura del Proyecto

El proyecto está organizado en capas:

```
lista_tareas_app/
│
├── main.py
├── modelos/
│   └── tarea.py
├── servicios/
│   └── tarea_servicio.py
└── ui/
    └── app_tkinter.py
```

* **Modelos:** Representación de datos (Tarea)
* **Servicios:** Lógica del negocio
* **UI:** Interfaz gráfica y eventos
* **Main:** Punto de entrada

---

## ⚙️ Tecnologías Utilizadas

* Python
* Tkinter
* PyInstaller
* Git & GitHub

---

## 🚀 Ejecución del Proyecto

### ▶️ Ejecutar desde código

```
python main.py
```

---

### 📦 Generar ejecutable

```
python -m PyInstaller --onefile --noconsole --name ListaTareas main.py
```

El ejecutable se genera en:

```
dist/ListaTareas.exe
```

---

## 📸 Evidencia

Se incluye captura del archivo ejecutable generado con PyInstaller.

---

## 📚 Buenas Prácticas Aplicadas

* Separación de responsabilidades (arquitectura por capas)
* Uso de eventos en GUI
* Control de versiones con Git
* Código modular y mantenible

---

## 👨‍💻 Autor

Proyecto desarrollado como parte de la Semana 15 - Aplicación GUI con Tkinter.
