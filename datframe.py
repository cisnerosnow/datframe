import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import cv2
import os
import sys
from pathlib import Path
from PIL import Image, ImageTk
import threading


def resource_path(relative_path):
    """Devuelve la ruta al recurso, funciona en desarrollo y en .exe compilado."""
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


class DatframeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("datframe - Frame Extractor")
        self.root.geometry("900x700")
        self.root.resizable(True, True)

        # Icono de la ventana (título + taskbar)
        icon_path = resource_path("logo.ico")
        if os.path.exists(icon_path):
            self.root.iconbitmap(icon_path)

        # Variables
        self.video_path = None
        self.cap = None
        self.total_frames = 0
        self.current_frame_num = 0
        self.is_playing = False
        self.video_fps = 30

        # Configurar estilo
        self.setup_style()

        # Crear widgets
        self.create_widgets()

        # Configurar atajos de teclado
        self.setup_keyboard_shortcuts()

    def setup_style(self):
        """Configurar el estilo de la aplicación"""
        style = ttk.Style()
        style.theme_use('clam')

        # Colores personalizados
        bg_color = "#1e1e1e"
        fg_color = "#ffffff"
        accent_color = "#0078d4"

        self.root.configure(bg=bg_color)

    def setup_keyboard_shortcuts(self):
        """Configurar atajos de teclado"""
        # Flechas izquierda/derecha para avanzar/retroceder frames
        self.root.bind('<Left>', self.previous_frame)
        self.root.bind('<Right>', self.next_frame)

        # Ctrl+S para guardar
        self.root.bind('<Control-s>', self.save_frame_shortcut)

        # Ctrl+O para abrir archivo
        self.root.bind('<Control-o>', self.open_file_shortcut)

        # Barra espaciadora para play/pause
        self.root.bind('<space>', self.toggle_play_shortcut)

    def previous_frame(self, event=None):
        """Retroceder un frame"""
        if self.cap is not None and self.current_frame_num > 0:
            if self.is_playing:
                self.toggle_play()
            new_frame = self.current_frame_num - 1
            self.show_frame(new_frame)
            self.time_slider.set(new_frame)

    def next_frame(self, event=None):
        """Avanzar un frame"""
        if self.cap is not None and self.current_frame_num < self.total_frames - 1:
            if self.is_playing:
                self.toggle_play()
            new_frame = self.current_frame_num + 1
            self.show_frame(new_frame)
            self.time_slider.set(new_frame)

    def save_frame_shortcut(self, event=None):
        """Atajo para guardar frame con Ctrl+S"""
        self.extract_frame()
        return "break"  # Prevenir comportamiento por defecto

    def open_file_shortcut(self, event=None):
        """Atajo para abrir archivo con Ctrl+O"""
        self.select_video()
        return "break"  # Prevenir comportamiento por defecto

    def toggle_play_shortcut(self, event=None):
        """Atajo para play/pause con barra espaciadora"""
        self.toggle_play()
        return "break"  # Prevenir comportamiento por defecto

    def create_widgets(self):
        """Crear todos los widgets de la interfaz"""

        # Marco superior - Título y créditos
        header_frame = tk.Frame(self.root, bg="#1e1e1e", height=80)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        header_frame.pack_propagate(False)

        title_label = tk.Label(
            header_frame,
            text="datframe",
            font=("Segoe UI", 28, "bold"),
            bg="#1e1e1e",
            fg="#0078d4"
        )
        title_label.pack(side=tk.TOP, pady=(5, 0))

        credit_label = tk.Label(
            header_frame,
            text="Made by @cisnerosnow",
            font=("Segoe UI", 10),
            bg="#1e1e1e",
            fg="#888888"
        )
        credit_label.pack(side=tk.TOP)

        # Marco de botones
        button_frame = tk.Frame(self.root, bg="#1e1e1e")
        button_frame.pack(fill=tk.X, padx=20, pady=5)

        select_btn = tk.Button(
            button_frame,
            text="📁 Seleccionar Video",
            command=self.select_video,
            font=("Segoe UI", 11, "bold"),
            bg="#0078d4",
            fg="white",
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor="hand2"
        )
        select_btn.pack(side=tk.LEFT, padx=5)

        extract_btn = tk.Button(
            button_frame,
            text="💾 Extraer Frame",
            command=self.extract_frame,
            font=("Segoe UI", 11, "bold"),
            bg="#28a745",
            fg="white",
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor="hand2"
        )
        extract_btn.pack(side=tk.LEFT, padx=5)

        # Label para mostrar el nombre del archivo
        self.file_label = tk.Label(
            button_frame,
            text="No hay video seleccionado",
            font=("Segoe UI", 10),
            bg="#1e1e1e",
            fg="#888888",
            anchor=tk.W
        )
        self.file_label.pack(side=tk.LEFT, padx=20, fill=tk.X, expand=True)

        # Marco del preview del video
        preview_frame = tk.Frame(self.root, bg="#2d2d2d", relief=tk.SOLID, bd=1)
        preview_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Canvas para mostrar el video
        self.canvas = tk.Canvas(
            preview_frame,
            bg="#000000",
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Texto de placeholder
        self.placeholder_text = self.canvas.create_text(
            450, 250,
            text="Selecciona un video para ver el preview",
            font=("Segoe UI", 14),
            fill="#666666"
        )

        # Marco de controles de reproducción
        controls_frame = tk.Frame(self.root, bg="#1e1e1e")
        controls_frame.pack(fill=tk.X, padx=20, pady=(0, 10))

        # Frame info
        info_frame = tk.Frame(controls_frame, bg="#1e1e1e")
        info_frame.pack(fill=tk.X, pady=(0, 5))

        self.time_label = tk.Label(
            info_frame,
            text="00:00:00 / 00:00:00",
            font=("Segoe UI", 10),
            bg="#1e1e1e",
            fg="#ffffff"
        )
        self.time_label.pack(side=tk.LEFT)

        self.frame_label = tk.Label(
            info_frame,
            text="Frame: 0 / 0",
            font=("Segoe UI", 10),
            bg="#1e1e1e",
            fg="#ffffff"
        )
        self.frame_label.pack(side=tk.RIGHT)

        # Slider de tiempo
        slider_frame = tk.Frame(controls_frame, bg="#1e1e1e")
        slider_frame.pack(fill=tk.X)

        self.time_slider = ttk.Scale(
            slider_frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            command=self.on_slider_change
        )
        self.time_slider.pack(fill=tk.X, side=tk.LEFT, expand=True, padx=(0, 10))
        self.time_slider.set(0)

        # Botón de play/pause
        self.play_btn = tk.Button(
            slider_frame,
            text="▶",
            command=self.toggle_play,
            font=("Segoe UI", 12, "bold"),
            bg="#0078d4",
            fg="white",
            relief=tk.FLAT,
            width=3,
            cursor="hand2"
        )
        self.play_btn.pack(side=tk.LEFT)

    def select_video(self):
        """Abrir diálogo para seleccionar video"""
        file_path = filedialog.askopenfilename(
            title="Seleccionar video",
            filetypes=[
                ("Archivos de video", "*.mp4 *.avi *.mov *.mkv *.flv *.wmv"),
                ("Todos los archivos", "*.*")
            ]
        )

        if file_path:
            self.load_video(file_path)

    def load_video(self, file_path):
        """Cargar el video seleccionado"""
        # Liberar el video anterior si existe
        if self.cap is not None:
            self.cap.release()

        self.video_path = file_path
        self.cap = cv2.VideoCapture(file_path)

        if not self.cap.isOpened():
            messagebox.showerror("Error", "No se pudo abrir el video")
            return

        # Obtener información del video
        self.total_frames = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.video_fps = self.cap.get(cv2.CAP_PROP_FPS)

        if self.total_frames == 0:
            messagebox.showerror("Error", "El video no tiene frames")
            return

        # Actualizar UI
        file_name = Path(file_path).name
        if len(file_name) > 50:
            file_name = file_name[:47] + "..."
        self.file_label.config(text=f"📹 {file_name}", fg="#ffffff")

        # Configurar slider
        self.time_slider.config(to=self.total_frames - 1)
        self.time_slider.set(0)

        # Eliminar texto placeholder
        self.canvas.delete(self.placeholder_text)

        # Mostrar primer frame
        self.show_frame(0)

    def show_frame(self, frame_number):
        """Mostrar un frame específico del video"""
        if self.cap is None:
            return

        frame_number = int(frame_number)
        self.current_frame_num = frame_number

        # Ir al frame específico
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        ret, frame = self.cap.read()

        if ret:
            # Convertir de BGR a RGB
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # Redimensionar frame para ajustarse al canvas
            canvas_width = self.canvas.winfo_width()
            canvas_height = self.canvas.winfo_height()

            if canvas_width > 1 and canvas_height > 1:
                frame_height, frame_width = frame.shape[:2]

                # Calcular escala manteniendo aspect ratio
                scale = min(canvas_width / frame_width, canvas_height / frame_height)
                new_width = int(frame_width * scale)
                new_height = int(frame_height * scale)

                frame = cv2.resize(frame, (new_width, new_height), interpolation=cv2.INTER_AREA)

                # Convertir a ImageTk
                image = Image.fromarray(frame)
                photo = ImageTk.PhotoImage(image=image)

                # Mostrar en canvas
                self.canvas.delete("all")
                self.canvas.create_image(
                    canvas_width // 2,
                    canvas_height // 2,
                    image=photo,
                    anchor=tk.CENTER
                )
                self.canvas.image = photo  # Mantener referencia

            # Actualizar labels de información
            current_time = frame_number / self.video_fps if self.video_fps > 0 else 0
            total_time = self.total_frames / self.video_fps if self.video_fps > 0 else 0

            self.time_label.config(
                text=f"{self.format_time(current_time)} / {self.format_time(total_time)}"
            )
            self.frame_label.config(
                text=f"Frame: {frame_number + 1} / {self.total_frames}"
            )

    def format_time(self, seconds):
        """Formatear segundos a HH:MM:SS"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"

    def on_slider_change(self, value):
        """Cuando el usuario mueve el slider"""
        if self.cap is not None and not self.is_playing:
            self.show_frame(float(value))

    def toggle_play(self):
        """Alternar reproducción del video"""
        if self.cap is None:
            return

        self.is_playing = not self.is_playing

        if self.is_playing:
            self.play_btn.config(text="⏸")
            threading.Thread(target=self.play_video, daemon=True).start()
        else:
            self.play_btn.config(text="▶")

    def play_video(self):
        """Reproducir el video"""
        while self.is_playing and self.current_frame_num < self.total_frames - 1:
            self.current_frame_num += 1
            self.root.after(0, self.show_frame, self.current_frame_num)
            self.root.after(0, self.time_slider.set, self.current_frame_num)

            # Delay basado en FPS
            delay = 1.0 / self.video_fps if self.video_fps > 0 else 0.033
            threading.Event().wait(delay)

        # Detener cuando termine
        if self.current_frame_num >= self.total_frames - 1:
            self.is_playing = False
            self.root.after(0, self.play_btn.config, {"text": "▶"})

    def extract_frame(self):
        """Extraer el frame actual"""
        if self.cap is None:
            messagebox.showwarning("Advertencia", "Primero debes seleccionar un video")
            return

        # Pausar si está reproduciendo
        if self.is_playing:
            self.toggle_play()

        # Pedir ubicación para guardar
        default_name = f"{Path(self.video_path).stem}_frame_{self.current_frame_num + 1}.png"

        save_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            initialfile=default_name,
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg"),
                ("All files", "*.*")
            ]
        )

        if save_path:
            # Leer el frame actual
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, self.current_frame_num)
            ret, frame = self.cap.read()

            if ret:
                cv2.imwrite(save_path, frame)
                messagebox.showinfo(
                    "Éxito",
                    f"Frame guardado exitosamente en:\n{save_path}\n\n"
                    f"Frame: {self.current_frame_num + 1} / {self.total_frames}"
                )
            else:
                messagebox.showerror("Error", "No se pudo leer el frame")

    def on_closing(self):
        """Limpiar al cerrar la aplicación"""
        if self.cap is not None:
            self.cap.release()
        self.root.destroy()


def main():
    root = tk.Tk()
    app = DatframeApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()
