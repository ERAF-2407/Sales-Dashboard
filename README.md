# Dashboard de Ventas Interactivo

Panel de visualización de datos de ventas con análisis interactivo y modo oscuro/claro.

![Dashboard Preview](docs/dashboard-preview.png)

## Características

### Interactividad
- **Filtros dinámicos**: Filtra por año, zona, producto, canal y prioridad
- **Ordenamiento de tablas**: Haz clic en los encabezados para ordenar
- **Paginación**: Navega entre los registros fácilmente
- **Exportación**: Descarga los datos filtrados en CSV
- **Descarga de gráficos**: Exporta cada gráfico como PNG

### Visualizaciones
- KPIs principales con animaciones
- Gráfico de ventas por zona geográfica
- Distribución por canal de venta (Online/Offline)
- Top 10 productos por ventas
- Tendencia mensual de ventas vs costes
- Tabla de datos detallada

### Tema
- Modo oscuro por defecto
- Alternancia a modo claro con un clic
- Diseño responsive para móviles y tablets

## Estructura del Proyecto

```
ventas/
├── data/
│   └── 1000-Registros-de-ventas.xlsx    # Datos fuente
├── src/
│   └── dashboard.html                     # Dashboard interactivo
├── docs/
│   └── dashboard-preview.png              # Capturas de pantalla
├── README.md
├── requirements.txt
└── .gitignore
```

## Requisitos

- Navegador web moderno (Chrome, Firefox, Safari, Edge)
- Servidor web local (opcional, para funcionalidad completa)

## Instalación

1. Clona el repositorio:
```bash
git clone https://github.com/tu-usuario/ventas-dashboard.git
cd ventas-dashboard
```

2. Sirve los archivos con un servidor web local:

**Con Python:**
```bash
# Python 3
python -m http.server 8000

# O con el script incluido
python serve.py
```

**Con Node.js:**
```bash
npx serve .
```

3. Abre en tu navegador:
```
http://localhost:8000/src/dashboard.html
```

## Uso

### Filtros
1. Selecciona un año para ver solo datos de ese período
2. Filtra por zona geográfica, tipo de producto, canal o prioridad
3. Los gráficos y KPIs se actualizan automáticamente
4. Usa "Resetear Filtros" para volver al estado inicial

### Exportar Datos
- Haz clic en "Exportar Datos" para descargar un CSV con los datos filtrados
- Cada gráfico tiene un botón "PNG" para descargar la visualización

### Cambiar Tema
- Haz clic en "Modo Oscuro/Claro" en la barra superior para alternar

## Tecnologías

- **HTML5/CSS3**: Estructura y estilos
- **JavaScript ES6+**: Lógica y procesamiento de datos
- **Plotly.js**: Visualizaciones interactivas
- **SheetJS (XLSX)**: Lectura de archivos Excel
- **CSS Variables**: Tema dinámico

## Datos

El archivo Excel contiene **1,000 registros** de ventas con las siguientes columnas:

| Columna | Tipo | Descripción |
|---------|------|-------------|
| ID Cliente | string | Identificador del cliente |
| Zona | string | Región geográfica (6 zonas) |
| País | string | País del cliente (184 países) |
| Tipo de producto | string | Categoría del producto (12 tipos) |
| Canal de venta | string | Online u Offline |
| Prioridad | string | Crítica, Alta, Media, Baja |
| Fecha pedido | datetime | Fecha del pedido (2020-2022) |
| ID Pedido | int | Identificador único del pedido |
| Fecha envio | datetime | Fecha de envío |
| Unidades | int | Cantidad vendida |
| Precio Unitario | float | Precio por unidad ($) |
| Coste unitario | float | Coste por unidad ($) |
| Importe venta total | float | Total de la venta ($) |
| Importe Coste total | float | Coste total de la transacción ($) |

## Análisis Incluidos

### KPIs Principales
- **Total Ventas**: Suma de todos los ingresos
- **Beneficio Total**: Ventas - Costes
- **Margen de Beneficio**: Porcentaje de rentabilidad
- **Unidades Vendidas**: Total de productos
- **Ticket Medio**: Promedio por transacción
- **Precio Unitario Medio**: Promedio por unidad

### Gráficos
1. **Ventas por Zona**: Comparación de ingresos por región
2. **Canal de Venta**: Proporción Online vs Offline
3. **Top Productos**: Los 10 productos más vendidos
4. **Tendencia Mensual**: Evolución de ventas y costes en el tiempo

## Personalización

### Añadir nuevos filtros
Edita la sección de filtros en `src/dashboard.html` y añade:
```html
<div class="filter-group">
    <label>Nuevo Filtro</label>
    <select id="filter-nuevo" onchange="applyFilters()">
        <option value="all">Todos</option>
    </select>
</div>
```

### Modificar colores
Los colores se definen en las variables CSS:
```css
:root {
    --accent-blue: #3B82F6;
    --accent-green: #10B981;
    /* ... */
}
```

## Contribuir

1. Haz fork del repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Haz commit de tus cambios (`git commit -m 'Añade nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## Licencia

MIT License - ver [LICENSE](LICENSE) para más detalles.

## Autor

Desarrollado como proyecto de análisis de datos con visualizaciones interactivas.

---

**Nota**: Para funcionalidad completa de lectura de Excel, el dashboard debe servirse desde un servidor web debido a restricciones CORS de los navegadores.