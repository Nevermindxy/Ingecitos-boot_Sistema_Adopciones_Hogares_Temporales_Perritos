from tkinter import filedialog, messagebox
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


class ExportadorReportes:
    @staticmethod
    def crear_excel(ruta, titulo, columnas, datos, notas=(), extras=()):
        libro = Workbook()
        hoja = libro.active
        hoja.title = 'Reporte'
        hoja.append(['HUELLITAS | Refugio de perritos'])
        hoja.append([titulo])
        hoja.append(['Generado: ' + datetime.now().strftime('%d/%m/%Y %H:%M')])
        for nota in notas:
            hoja.append([nota])

        def tabla(destino, encabezados, filas):
            destino.append(list(encabezados))
            for celda in destino[destino.max_row]:
                celda.font = Font(bold=True, color='FFFFFF')
                celda.fill = PatternFill('solid', fgColor='2B6CB0')
            for fila in filas:
                destino.append(list(fila))
                for celda in destino[destino.max_row]:
                    if isinstance(celda.value, str):
                        celda.data_type = 's'
                    celda.alignment = Alignment(vertical='top', wrap_text=True)
                    if destino.max_row % 2 == 0:
                        celda.fill = PatternFill('solid', fgColor='EDF2F7')
            for columna in destino.columns:
                ancho = max(len(str(c.value or '')) for c in columna)
                destino.column_dimensions[get_column_letter(columna[0].column)].width = min(55, max(14, ancho + 3))

        hoja.append([])
        encabezado = hoja.max_row + 1
        tabla(hoja, columnas, datos)
        hoja.freeze_panes = f'A{encabezado + 1}'
        hoja.auto_filter.ref = f'A{encabezado}:{get_column_letter(len(columnas))}{hoja.max_row}'
        hoja['A1'].font = Font(bold=True, size=15, color='2B6CB0')
        for nombre, cols, filas in extras:
            adicional = libro.create_sheet(nombre[:31])
            tabla(adicional, cols, filas)
        libro.save(ruta)

    @classmethod
    def generar_excel(cls, parent, titulo, columnas, datos, notas=(), extras=()):
        if not datos:
            messagebox.showwarning("Excel", "No hay datos para exportar.", parent=parent)
            return
        ruta = filedialog.asksaveasfilename(parent=parent, defaultextension='.xlsx', filetypes=[('Libro de Excel', '*.xlsx')], initialfile='Reporte_Huellitas.xlsx')
        if not ruta:
            return
        try:
            cls.crear_excel(ruta, titulo, columnas, datos, notas, extras)
            messagebox.showinfo('Excel', 'Reporte guardado correctamente.', parent=parent)
        except Exception as error:
            messagebox.showerror('Excel', str(error), parent=parent)
