import tkinter as tk
from tkinter import filedialog, messagebox
import shutil
from pathlib import Path
import re

# Límite máximo de archivos por carpeta
MAX_ARCHIVOS = 1300


def orden_natural(ruta):
    """
    Divide la ruta en texto y números para asegurar que 'serie_2'
    se ordene antes que 'serie_10' de forma lógica.
    """
    return [int(texto) if texto.isdigit() else texto.lower()
            for texto in re.split(r'(\d+)', str(ruta))]


def es_carpeta_destino(nombre):
    """
    Verifica si una carpeta es parte de las de destino (serie_0, serie_0_parte_2, etc.)
    """
    return bool(re.match(r"^serie_0(_parte_\d+)?$", nombre))


def seleccionar_carpeta():
    carpeta_seleccionada = filedialog.askdirectory(title="Seleccionar Carpeta Principal")
    if carpeta_seleccionada:
        ruta_carpeta_var.set(carpeta_seleccionada)


def procesar_archivos():
    carpeta_raiz = ruta_carpeta_var.get()
    if not carpeta_raiz:
        messagebox.showwarning("Advertencia", "Por favor, selecciona una carpeta primero.")
        return

    ruta_raiz = Path(carpeta_raiz)

    # 1. Recopilar y ordenar archivos a mover
    archivos_a_mover = []
    for ruta_archivo in ruta_raiz.rglob("*"):
        if ruta_archivo.is_file():
            # Excluir archivos que ya están dentro de cualquier carpeta destino
            en_destino = any(es_carpeta_destino(padre.name) for padre in ruta_archivo.parents)
            if not en_destino:
                archivos_a_mover.append(ruta_archivo)

    if not archivos_a_mover:
        messagebox.showinfo("Información", "No se encontraron archivos nuevos para mover.")
        return

    # Ordenar las rutas de forma natural (serie_1, luego serie_2, luego serie_10...)
    archivos_a_mover.sort(key=orden_natural)

    # 2. Determinar la carpeta de destino actual y contar preexistentes
    parte_actual = 1

    while True:
        nombre_carpeta = "serie_0" if parte_actual == 1 else f"serie_0_parte_{parte_actual}"
        ruta_destino_actual = ruta_raiz / nombre_carpeta

        if not ruta_destino_actual.exists():
            ruta_destino_actual.mkdir()
            conteo_actual = 0
            break
        else:
            # Contar solo archivos directamente en la carpeta
            archivos_en_carpeta = len([f for f in ruta_destino_actual.iterdir() if f.is_file()])
            if archivos_en_carpeta < MAX_ARCHIVOS:
                conteo_actual = archivos_en_carpeta
                break
            else:
                parte_actual += 1

    # 3. Mover archivos respetando el límite
    archivos_movidos = 0
    archivos_omitidos = 0

    for src in archivos_a_mover:
        # Si llegamos al límite en la carpeta actual, pasamos a la siguiente
        if conteo_actual >= MAX_ARCHIVOS:
            parte_actual += 1
            nombre_carpeta = f"serie_0_parte_{parte_actual}"
            ruta_destino_actual = ruta_raiz / nombre_carpeta
            ruta_destino_actual.mkdir(exist_ok=True)
            conteo_actual = 0

        dst = ruta_destino_actual / src.name

        # Mover sin renombrar
        if not dst.exists():
            try:
                shutil.move(str(src), str(dst))
                conteo_actual += 1
                archivos_movidos += 1
            except Exception as e:
                print(f"Error moviendo {src.name}: {e}")
                archivos_omitidos += 1
        else:
            archivos_omitidos += 1

    mensaje = f"¡Operación completada!\nSe movieron {archivos_movidos} archivos en total.\nEl proceso terminó en la carpeta '{nombre_carpeta}'."
    if archivos_omitidos > 0:
        mensaje += f"\n\nSe omitieron {archivos_omitidos} archivos (nombres duplicados o errores de lectura)."

    messagebox.showinfo("Éxito", mensaje)


# --- Configuración de la Interfaz Gráfica Sencilla ---
root = tk.Tk()
root.title("DICOM Consolider v2")
root.geometry("450x180")
root.configure(bg="#D4D0C8")
root.resizable(False, False)

fuente_win98 = ("MS Sans Serif", 8)
color_fondo = "#D4D0C8"

ruta_carpeta_var = tk.StringVar()

marco_principal = tk.Frame(root, bg=color_fondo, relief=tk.RAISED, borderwidth=2)
marco_principal.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

lbl_titulo = tk.Label(marco_principal, text=f"Límite activo: {MAX_ARCHIVOS} archivos por carpeta", bg=color_fondo,
                      font=fuente_win98)
lbl_titulo.pack(anchor="w", padx=10, pady=(10, 5))

marco_ruta = tk.Frame(marco_principal, bg=color_fondo)
marco_ruta.pack(fill=tk.X, padx=10, pady=5)

ent_ruta = tk.Entry(marco_ruta, textvariable=ruta_carpeta_var, font=fuente_win98, state='readonly', relief=tk.SUNKEN,
                    borderwidth=2)
ent_ruta.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

btn_examinar = tk.Button(marco_ruta, text="Examinar...", font=fuente_win98, bg=color_fondo, relief=tk.RAISED,
                         borderwidth=2, command=seleccionar_carpeta)
btn_examinar.pack(side=tk.RIGHT)

btn_procesar = tk.Button(marco_principal, text="Consolidar Archivos", font=fuente_win98, bg=color_fondo,
                         relief=tk.RAISED, borderwidth=2, command=procesar_archivos)
btn_procesar.pack(pady=15)

root.mainloop()