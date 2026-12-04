from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from tkinter import ttk, messagebox, Toplevel, StringVar
from calendario import DateEntry
from exportaciones import ExportadorReportes
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def dias_albergue(registro, inicio, fin, estancias, adopcion=None):
    """Cuenta días desde el ingreso, excluyendo salidas y uniendo ausencias."""
    desde = max(registro, inicio)
    hasta = min(fin + timedelta(days=1), adopcion or date.max)
    if hasta <= desde: return 0
    intervalos = sorted((max(desde,a), min(hasta,b or hasta)) for a,b in estancias)
    cursor = desde
    fuera = 0
    for a,b in intervalos:
        a = max(a,cursor)
        if b > a:
            fuera += (b-a).days
            cursor = b
    return (hasta-desde).days-fuera


class CostosAlimentacion:
    columnas = ('ID','Perrito','Estado actual','Días','Costo diario (Bs)','Total (Bs)')
    def __init__(self,parent,db):
        self.parent,self.db=parent,db
        self.datos=[]; self.notas=[]
        ttk.Label(parent,text='Costos de alimentación',style='Titulo.TLabel').pack(pady=12)
        panel=ttk.Frame(parent); panel.pack(padx=12,pady=8)
        ttk.Label(panel,text='Desde').grid(row=0,column=0)
        self.inicio=DateEntry(panel,width=18); self.inicio.grid(row=0,column=1,padx=5)
        self.inicio.set_date(date.today().replace(day=1))
        ttk.Label(panel,text='Hasta').grid(row=0,column=2)
        self.fin=DateEntry(panel,width=18); self.fin.grid(row=0,column=3,padx=5)
        ttk.Label(panel,text='Bs por día').grid(row=1,column=0,pady=8)
        self.tarifa=StringVar(master=parent,value='6.00')
        ttk.Entry(panel,textvariable=self.tarifa,width=12).grid(row=1,column=1)
        ttk.Button(panel,text='Calcular costos',style='Primario.TButton',command=self.calcular).grid(row=1,column=3)
        self.resumen=ttk.Label(parent,text=''); self.resumen.pack(pady=5)
        marco=ttk.Frame(parent); marco.pack(fill='both',expand=True,padx=12,pady=8)
        self.tabla=ttk.Treeview(marco,columns=self.columnas,show='headings')
        for col,ancho in zip(self.columnas,(45,130,140,70,120,120)):
            self.tabla.heading(col,text=col); self.tabla.column(col,width=ancho,anchor='center')
        scroll=ttk.Scrollbar(marco,command=self.tabla.yview); scroll.pack(side='right',fill='y'); self.tabla.configure(yscrollcommand=scroll.set); self.tabla.pack(fill='both',expand=True)
        botones=ttk.Frame(parent); botones.pack(pady=10)
        self.grafica=ttk.Button(botones,text='Mostrar gráfica',command=self.mostrar_grafica); self.grafica.pack(side='left',padx=6)
        self.excel=ttk.Button(botones,text='Generar Excel',style='Excel.TButton',command=self.exportar); self.excel.pack(side='left',padx=6)
        self.calcular()

    def calcular(self):
        self.grafica.state(['disabled']); self.excel.state(['disabled'])
        self.tabla.delete(*self.tabla.get_children()); self.resumen.config(text=''); self.datos=[]
        try:
            inicio,fin=self.inicio.get_date(),self.fin.get_date()
            tarifa=Decimal(self.tarifa.get().replace(',','.'))
            if inicio>fin or fin>date.today() or not tarifa.is_finite() or not 0<tarifa<=100000 or tarifa!=tarifa.quantize(Decimal('.01')): raise ValueError()
        except (ValueError,InvalidOperation):
            messagebox.showwarning('Datos','Selecciona fechas válidas hasta hoy y un costo positivo de hasta dos decimales.',parent=self.parent); return
        def consultar(sql):
            c=self.db.ejecutar(sql)
            if c is None: raise RuntimeError('No se pudieron consultar los datos.')
            return c.fetchall()
        try:
            perros=consultar('SELECT id_perro,nombre,estado,fecha_registro FROM perro ORDER BY id_perro')
            asignaciones=consultar('SELECT id_perro,fecha_inicio,finalizada,fecha_cierre FROM asignacion_temporal')
            adopciones=consultar('SELECT id_perro,MIN(fecha_adopcion) FROM adopcion GROUP BY id_perro')
            salidas=dict(adopciones); estancias={}
            for idp,a,finalizada,b in asignaciones:
                if not a or (finalizada and (not b or b<a)): raise ValueError('Hay asignaciones con fechas incompletas o incoherentes.')
                estancias.setdefault(idp,[]).append((a,b if finalizada else None))
            for idp,nombre,estado,registro in perros:
                if not registro or (estado=='Adoptado' and not salidas.get(idp)) or (estado=='Hogar Temporal' and not any(b is None for a,b in estancias.get(idp,[]))): raise ValueError(f'Historial incompleto del perrito {nombre}.')
                dias=dias_albergue(registro,inicio,fin,estancias.get(idp,[]),salidas.get(idp))
                if dias: self.datos.append((idp,nombre,estado,dias,f'{tarifa:.2f}',f'{dias*tarifa:.2f}'))
        except (RuntimeError,ValueError) as error:
            self.datos=[]; messagebox.showerror('Costos',str(error),parent=self.parent); return
        total_dias=sum(f[3] for f in self.datos); total=total_dias*tarifa
        self.notas=[f'Periodo: {inicio:%d/%m/%Y} al {fin:%d/%m/%Y}',f'Tarifa diaria: Bs {tarifa:.2f}',f'Total: {total_dias} días-perro | Bs {total:.2f}', 'Estimación exclusiva de alimentación. Se incluye el día de ingreso o retorno y se excluye el día de salida.']
        for fila in self.datos: self.tabla.insert('', 'end',values=fila)
        self.resumen.config(text=self.notas[2]); self.excel.state(['!disabled'])
        if self.datos: self.grafica.state(['!disabled'])

    def exportar(self):
        ExportadorReportes.generar_excel(self.parent,'Costos de alimentación',self.columnas,[(*f[:4], float(f[4]), float(f[5])) for f in self.datos],self.notas)

    def mostrar_grafica(self):
        ventana=Toplevel(self.parent); ventana.title('Costos por perrito'); ventana.geometry('760x520')
        fig=Figure(figsize=(7,4)); ax=fig.add_subplot(111)
        ax.barh([f'{f[1]} ({f[0]})' for f in self.datos],[float(f[5]) for f in self.datos],color='#2B6CB0'); ax.set_xlabel('Costo estimado (Bs)'); fig.tight_layout()
        canvas=FigureCanvasTkAgg(fig,master=ventana); canvas.draw(); canvas.get_tk_widget().pack(fill='both',expand=True)
