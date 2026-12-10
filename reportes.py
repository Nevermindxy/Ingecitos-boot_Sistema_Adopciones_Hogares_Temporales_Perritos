from tkinter import *
from tkinter import ttk
from contabilidad import CostosAlimentacion
from exportaciones import ExportadorReportes
from markov import ModeloMarkov, GraficaEstadistica

class GestionReportes:
    def __init__(self, parent, db):
        self.parent = parent
        self.db = db
        self.crear_widgets()

    def crear_widgets(self):
        ttk.Label(self.parent, text="Panel de Reportes y Estadísticas", style="Titulo.TLabel").pack(pady=20)

        panel = ttk.Frame(self.parent)
        panel.pack(fill=X, padx=35, pady=12)
        opciones = [
            ('Estadísticas del sistema', 'Distribución de perritos por estado', self.abrir_estadistica, 'ReporteAzul.TButton'),
            ('Proyección dinámica (Markov)', 'Simulación de cambios de estado', self.abrir_grafica_markov, 'ReporteMorado.TButton'),
            ('Perritos adoptados', 'Historial detallado de adopciones', self.abrir_detalle_adopciones, 'ReporteVerde.TButton'),
            ('Costos de alimentación', 'Costo diario y acumulado en el albergue', self.abrir_costos, 'ReporteOro.TButton')]
        for i, (titulo, detalle, accion, estilo) in enumerate(opciones):
            tarjeta = ttk.Frame(panel, style='Card.TFrame', padding=14)
            tarjeta.grid(row=i//2,column=i%2,sticky='nsew',padx=8,pady=8)
            ttk.Label(tarjeta,text=detalle,style='Reporte.TLabel').pack(pady=(0,10))
            ttk.Button(tarjeta,text=titulo,style=estilo,command=accion).pack(fill=X)
        for i in range(2): panel.columnconfigure(i,weight=1)

    def abrir_costos(self):
        ventana=Toplevel(self.parent)
        ventana.title('Costos de alimentación')
        ventana.geometry('900x540')
        CostosAlimentacion(ventana,self.db)

    def abrir_estadistica(self):
        ventana = Toplevel(self.parent)
        ventana.title("Estadística del Sistema")
        ventana.geometry("650x480")
        GraficaEstadistica(ventana, self.db)

    def abrir_grafica_markov(self):
        ventana = Toplevel(self.parent)
        ventana.title("Modelo Dinámico de Markov")
        ventana.geometry("800x580")
        ModeloMarkov(ventana, self.db)

    def abrir_detalle_adopciones(self):
        ventana = Toplevel(self.parent)
        ventana.title("Reporte Exacto de Perritos Adoptados")
        ventana.geometry("1050x480")
        ventana.configure(bg="#F4F7F6")

        ttk.Label(ventana, text="Historial Detallado de Adopciones", style="Titulo.TLabel").pack(pady=(12, 8))

        frame_tabla = ttk.Frame(ventana)
        frame_tabla.pack(fill=BOTH, expand=True, padx=15, pady=8)

        columnas = ("id", "perro", "raza", "edad", "ci", "adoptante", "telefono", "direccion", "fecha", "obs")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")

        encabezados = [
            ("id", "ID", 45),
            ("perro", "Perrito", 110),
            ("raza", "Raza", 110),
            ("edad", "Edad", 55),
            ("ci", "CI", 100),
            ("adoptante", "Adoptante", 160),
            ("telefono", "Teléfono", 100),
            ("direccion", "Dirección", 170),
            ("fecha", "Fecha Adopción", 110),
            ("obs", "Observaciones", 300),
        ]

        for col, texto, ancho in encabezados:
            tabla.heading(col, text=texto)
            tabla.column(col, width=ancho, anchor="center", stretch=False)

        scroll_y = ttk.Scrollbar(frame_tabla, orient="vertical", command=tabla.yview)
        tabla.configure(yscrollcommand=scroll_y.set)
        scroll_x = ttk.Scrollbar(frame_tabla, orient="horizontal", command=tabla.xview)
        tabla.configure(xscrollcommand=scroll_x.set)
        scroll_x.pack(side=BOTTOM, fill=X)
        tabla.pack(side=LEFT, fill=BOTH, expand=True)
        scroll_y.pack(side=RIGHT, fill=Y)

        sql = """
            SELECT
                a.id_adopcion,
                p.nombre,
                p.raza,
                p.edad,
                ad.ci,
                CONCAT(ad.nombre, ' ', ad.apellido),
                ad.telefono,
                ad.direccion,
                a.fecha_adopcion, COALESCE(a.observaciones, '')
            FROM adopcion a
            INNER JOIN perro p ON a.id_perro = p.id_perro
            INNER JOIN adoptante ad ON a.ci = ad.ci
            ORDER BY a.fecha_adopcion DESC
        """
        cursor = self.db.ejecutar(sql)
        registros = cursor.fetchall() if cursor else []

        tabla.tag_configure("par", background="#EDF2F7")
        tabla.tag_configure("impar", background="#FFFFFF")

        for i, fila in enumerate(registros):
            tag = "par" if i % 2 == 0 else "impar"
            tabla.insert("", END, values=fila, tags=(tag,))

        ttk.Label(
            ventana,
            text=f"Total de adopciones registradas: {len(registros)}",
            font=("Segoe UI", 10, "bold")
        ).pack(pady=(4, 12))


        if cursor is not None:
            ttk.Button(ventana,text="Generar Excel",style="Excel.TButton",command=lambda: ExportadorReportes.generar_excel(ventana,"Perritos adoptados",[e[1] for e in encabezados],registros,[f"Total de adopciones: {len(registros)}"])).pack(pady=8)
